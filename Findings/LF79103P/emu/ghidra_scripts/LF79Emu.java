// Function-level P-code emulation of the LF79103P ROM (Ghidra EmulatorHelper).
//
// Args: <spec file> <report file>
//
// Spec file: one or more cases. '#' starts a comment. Numbers accept 0x hex or decimal.
//   case <name>
//   pc <addr>                  entry point (required)
//   boot                       first run the power-on path (reset 0xE8, SP 0xFFFA0000) to main 0xCA0 with
//                              every RAM/IO value as the boot code leaves it (initialised-data copy, init
//                              routines); then apply this case's reg/fill/mem/stackarg lines and run pc
//   bootuntil <addr>           with 'boot': stop the power-on run at <addr> instead of 0xCA0
//   preset <addr> <size> <v>   memory value set before 'boot' (e.g. a peripheral status register the
//                              boot code polls); re-applied after boot
//   iostub <addr> <byte>       every read of that byte returns <byte> (a peripheral that sets status bits
//                              on its own); applies during 'boot' as well
//   iocounter <addr> <size> <step>  a free-running counter: each read of the register returns the
//                              previous value + <step> (big-endian, size 1/2/4); applies during 'boot'
//   entryframe <w0> [<w1> ...] 32-bit words written at @(0,r15), @(4,r15), ... before every entry (pc and
//                              each call): the frame an OS task entry expects its caller to have pushed;
//                              the token 'ret' stands for the return sentinel
//   pin <addr> <size> <v> [<from> <to>]  stimulus: memory written before every entry (pc and each call);
//                              optional entry-index window [from, to) (entry 0 = pc), e.g. a starter pulse
//   stackguard                 stop with STACK when r15 leaves RAM (0xFFF80000-0xFFFA0000) after a step
//   repeat <n>                 run the 'call' list n times (periodic-task loops)
//   call <addr>                after a RETURNED end, call <addr> next with RAM kept (repeatable,
//                              in order; r15/PR reset to their entry values, other registers kept)
//   reg <name> <value>         any SLEIGH register: r0-r15, pr, sr, gbr, mach, macl, fpscr, fpul, fr0-fr15
//   mem <addr> <size> <value>  big-endian store before the run (size 1, 2 or 4)
//   fill <addr> <len> <byte>   fill a range before the run ('mem' lines apply after all fills)
//   stackarg <n> <value>       4-byte word at @(4*n, r15) at entry (stack arguments)
//   stub <addr> [<r0 value>]   when execution reaches <addr>, return at once (PC = PR), optional r0
//   follow <addr>              with 'nocalls', still execute calls to <addr>
//   nocalls                    stub every call target not listed by 'follow' (r0 left unchanged)
//   poke <addr> reg <name> <v> when execution reaches <addr> (every time), set a register first
//   poke <addr> mem <a> <sz> <v>  same for memory
//   logcall <addr>             each time execution reaches <addr>, record PR (return address) and r4-r7
//   expectcall <addr> <ret> <r4>  assert a logged call to <addr> with that return address and r4
//   stopat <addr>              end the case when execution reaches <addr>
//   maxsteps <n>               instruction limit (default 200000)
//   watch <lo> <hi>            only report writes in [lo, hi) (repeatable; default: every write)
//   dump <addr> <size>         report bytes after the run
//   trace <lo> <hi>            report every executed PC in [lo, hi), in order, with r0 and T after it
//   expect <addr> <size> <v>   assert memory after the run (big-endian)
//   expectmask <addr> <size> <mask> <v>  assert (memory & mask) == v after the run
//   expectreg <name> <v>       assert a register after the run
//   expectend <REASON>         assert the end reason starts with REASON (e.g. RETURNED)
//   samewrites <case>          assert the final value of every written address outside the emulated
//                              stack (0xFFF9E000-0xFFF9F0FF) equals that of an earlier case, address set included
// Any failed assertion fails the script (and run_headless.sh) after the report is written.
//   end
//
// Defaults per case: r15 = 0xFFF9F000 (stack args above it), PR = return sentinel 0xF0000000,
// SR = 0 (T clear), FPSCR = 0x00040001 (SH-2A reset value). RAM (0xFFF80000-0xFFF9FFFF) and IO
// (0xFFFE0000-0xFFFFFFFF) start as zero; IO reads are logged so peripheral inputs are visible.
//
// Delay-slot gate (OPEN_QUESTIONS_PLAN.md section 1.1): before each instruction, if it is a delayed
// branch whose slot holds a PC-relative load (mov.w/mov.l @(disp,PC), mova), the case stops with
// GATE. Ghidra would compute that literal from the slot address; the run must not choose a rule.
//
// SH-2A fix-up (Ghidra superh.sinc): 'mov.{b,w,l} Rn,@-Rn' (same register) must store the value Rn had
// before the decrement; SLEIGH decrements first and stores the new value. The firmware relies on the hardware
// behaviour (CPU self-test 0xB8B94 saves r15 with mov.l r15,@-r15 and restores it with mov.l @r15+,r15), so
// after such an instruction the harness rewrites the stored value with the pre-decrement register value.
// FPU fix-up: SLEIGH float p-code rounds to nearest and ignores FPSCR.RM / DN. The ECU runs with FPSCR = 0x00040001
// (RM = round to zero, DN = 1) from reset. For single-precision fadd/fsub/fmul/fdiv (0xFnm0-0xFnm3, PR = 0) the
// harness recomputes FRn exactly (BigDecimal), rounds toward zero when RM = 1 (also for 'float FPUL,FRn', 0xFn2D), flushes denormal inputs/results to
// zero when DN = 1, and returns the SH quiet NaN 0x7FBFFFFF for NaN results. Other float instructions are as SLEIGH
// models them (fsqrt, fmac and float<->int conversions are not corrected).
// Write attribution: a store in a branch delay slot is reported with the branch's PC, because the
// emulator steps a delayed branch and its slot as one unit.
// Report per case: end reason, steps, final registers, writes (pc, addr, size, value), first reads
// of RAM never written in the run (inputs), IO reads, stubbed calls, dumps.
// @category LF79103P
import ghidra.app.emulator.EmulatorHelper;
import ghidra.app.emulator.MemoryAccessFilter;
import ghidra.app.script.GhidraScript;
import ghidra.program.model.address.Address;
import ghidra.program.model.address.AddressSpace;
import ghidra.program.model.listing.Instruction;
import ghidra.program.model.symbol.FlowType;
import java.io.PrintWriter;
import java.math.BigInteger;
import java.nio.file.*;
import java.util.*;

public class LF79Emu extends GhidraScript {
    static final long SENTINEL = 0xF0000000L;
    static final long RAM_LO = 0xFFF80000L, RAM_HI = 0xFFFA0000L, IO_LO = 0xFFFE0000L;

    static long num(String s) {
        s = s.trim().toLowerCase();
        return s.startsWith("0x") ? Long.parseUnsignedLong(s.substring(2), 16) : Long.parseLong(s);
    }

    static class Case {
        String name; Long pc; int maxSteps = 200000; boolean noCalls, boot, stackGuard; int repeat = 1; long bootUntil = 0xCA0;
        List<String[]> presets = new ArrayList<>();
        Map<Long, Byte> ioStubs = new HashMap<>();
        Map<Long, long[]> ioCounters = new HashMap<>();   // addr -> {size, step, value}
        List<Long> entryFrame = new ArrayList<>();
        List<long[]> pins = new ArrayList<>();   // addr, size, value, from, to
        List<Long> calls = new ArrayList<>();
        Map<Long, List<String[]>> pokes = new HashMap<>();
        Set<Long> logCalls = new HashSet<>();
        List<long[]> expectCalls = new ArrayList<>();
        List<String[]> regs = new ArrayList<>(), mems = new ArrayList<>(), stackArgs = new ArrayList<>(),
            fills = new ArrayList<>();
        Map<Long, Long> stubs = new LinkedHashMap<>();   // value null = leave r0
        Set<Long> follow = new HashSet<>(), stopAt = new HashSet<>();
        List<long[]> watch = new ArrayList<>(), dumps = new ArrayList<>(), expects = new ArrayList<>(),
            trace = new ArrayList<>();
        List<String[]> expectRegs = new ArrayList<>();
        String expectEnd, sameWrites;
    }
    static final long STK_LO = 0xFFF9E000L, STK_HI = 0xFFF9F100L;
    Map<String, Map<Long, Long>> finalWrites = new HashMap<>();
    int failures = 0;

    List<Case> parse(Path p) throws Exception {
        List<Case> out = new ArrayList<>(); Case c = null; int ln = 0;
        for (String raw : Files.readAllLines(p)) {
            ln++;
            String line = raw.replaceAll("#.*", "").trim();
            if (line.isEmpty()) continue;
            String[] t = line.split("\\s+");
            String k = t[0];
            if (k.equals("case")) { c = new Case(); c.name = t.length > 1 ? t[1] : ("case" + out.size()); continue; }
            if (c == null) throw new IllegalArgumentException("line " + ln + ": directive outside a case");
            switch (k) {
                case "pc": c.pc = num(t[1]); break;
                case "call": c.calls.add(num(t[1])); break;
                case "boot": c.boot = true; break;
                case "stackguard": c.stackGuard = true; break;
                case "pin": c.pins.add(new long[] {num(t[1]), num(t[2]), num(t[3]),
                    t.length > 4 ? num(t[4]) : 0, t.length > 5 ? num(t[5]) : Long.MAX_VALUE}); break;
                case "entryframe": for (int i = 1; i < t.length; i++) c.entryFrame.add(t[i].equals("ret") ? SENTINEL : num(t[i])); break;
                case "bootuntil": c.bootUntil = num(t[1]); break;
                case "preset": c.presets.add(new String[] {t[1], t[2], t[3]}); break;
                case "iostub": c.ioStubs.put(num(t[1]), (byte) num(t[2])); break;
                case "iocounter": c.ioCounters.put(num(t[1]), new long[] {num(t[2]), num(t[3]), 0}); break;
                case "repeat": c.repeat = (int) num(t[1]); break;
                case "logcall": c.logCalls.add(num(t[1])); break;
                case "expectcall": c.expectCalls.add(new long[] {num(t[1]), num(t[2]), num(t[3])}); c.logCalls.add(num(t[1])); break;
                case "poke": c.pokes.computeIfAbsent(num(t[1]), x -> new ArrayList<>())
                    .add(Arrays.copyOfRange(t, 2, t.length)); break;
                case "reg": c.regs.add(new String[] {t[1], t[2]}); break;
                case "mem": c.mems.add(new String[] {t[1], t[2], t[3]}); break;
                case "fill": c.fills.add(new String[] {t[1], t[2], t[3]}); break;
                case "stackarg": c.stackArgs.add(new String[] {t[1], t[2]}); break;
                case "stub": c.stubs.put(num(t[1]), t.length > 2 ? num(t[2]) : null); break;
                case "follow": c.follow.add(num(t[1])); break;
                case "nocalls": c.noCalls = true; break;
                case "stopat": c.stopAt.add(num(t[1])); break;
                case "maxsteps": c.maxSteps = (int) num(t[1]); break;
                case "watch": c.watch.add(new long[] {num(t[1]), num(t[2])}); break;
                case "dump": c.dumps.add(new long[] {num(t[1]), num(t[2])}); break;
                case "trace": c.trace.add(new long[] {num(t[1]), num(t[2])}); break;
                case "expect": c.expects.add(new long[] {num(t[1]), num(t[2]), num(t[3]), -1L}); break;
                case "expectmask": c.expects.add(new long[] {num(t[1]), num(t[2]), num(t[4]), num(t[3])}); break;
                case "expectreg": c.expectRegs.add(new String[] {t[1], t[2]}); break;
                case "expectend": c.expectEnd = t[1]; break;
                case "samewrites": c.sameWrites = t[1]; break;
                case "end":
                    if (c.pc == null) throw new IllegalArgumentException("case " + c.name + ": no pc");
                    if (c.repeat > 1) {
                        List<Long> once = new ArrayList<>(c.calls);
                        for (int i = 1; i < c.repeat; i++) c.calls.addAll(once);
                    }
                    out.add(c); c = null; break;
                default: throw new IllegalArgumentException("line " + ln + ": unknown directive " + k);
            }
        }
        if (c != null) throw new IllegalArgumentException("case " + c.name + ": missing end");
        return out;
    }

    static long be(byte[] v) { long x = 0; for (byte b : v) x = (x << 8) | (b & 0xFF); return x; }

    int w(long a) throws Exception { return getShort(toAddr(a)) & 0xFFFF; }

    static boolean delayed(int x) {
        int h = x >> 12;
        if (h == 0xA || h == 0xB) return true;                       // bra, bsr
        if ((x & 0xFF00) == 0x8D00 || (x & 0xFF00) == 0x8F00) return true; // bt/s, bf/s
        int lo = x & 0xF0FF;
        return lo == 0x0023 || lo == 0x0003 || lo == 0x402B || lo == 0x400B || x == 0x000B || x == 0x002B;
    }

    static final java.math.MathContext MC = new java.math.MathContext(80, java.math.RoundingMode.DOWN);

    static boolean isDenorm(int b) { return (b & 0x7F800000) == 0 && (b & 0x007FFFFF) != 0; }

    // Round an exact value to float toward zero (rz) or to nearest; dn flushes denormal results.
    static int toFloatBits(java.math.BigDecimal x, boolean rz, boolean dn) {
        if (x.signum() == 0) return 0;
        float f = (float) x.doubleValue();
        if (rz) {
            java.math.BigDecimal ax = x.abs();
            if (Float.isInfinite(f)) f = Math.copySign(Float.MAX_VALUE, f);
            while (new java.math.BigDecimal(Math.abs(f)).compareTo(ax) > 0) f = Math.nextAfter(f, 0.0);
            while (true) {
                float g = Math.nextAfter(f, f < 0 ? Double.NEGATIVE_INFINITY : Double.POSITIVE_INFINITY);
                if (Float.isInfinite(g) || new java.math.BigDecimal(Math.abs(g)).compareTo(ax) > 0) break;
                f = g;
            }
            if (f == 0.0f && x.signum() < 0) f = -0.0f;
        }
        int b = Float.floatToRawIntBits(f);
        if (dn && isDenorm(b)) b &= 0x80000000;
        return b;
    }

    // Returns the corrected FRn bits, or null to keep SLEIGH's result.
    static Integer fpuFix(int op, int nb, int mb, boolean rz, boolean dn) {
        if (dn) { if (isDenorm(nb)) nb &= 0x80000000; if (isDenorm(mb)) mb &= 0x80000000; }
        float n = Float.intBitsToFloat(nb), m = Float.intBitsToFloat(mb);
        float j = op == 0 ? n + m : op == 1 ? n - m : op == 2 ? n * m : n / m;
        if (Float.isNaN(n) || Float.isNaN(m) || Float.isNaN(j)) return 0x7FBFFFFF;
        if (Float.isInfinite(n) || Float.isInfinite(m) || Float.isInfinite(j) && !(op == 3 && m == 0.0f && n != 0.0f)
                && (Float.isInfinite(n) || Float.isInfinite(m))) return Float.floatToRawIntBits(j);
        if (op == 3 && m == 0.0f) return Float.floatToRawIntBits(j);   // division by zero: signed infinity
        java.math.BigDecimal a = new java.math.BigDecimal(n), b = new java.math.BigDecimal(m), r;
        switch (op) {
            case 0: r = a.add(b); break;
            case 1: r = a.subtract(b); break;
            case 2: r = a.multiply(b); break;
            default: r = a.divide(b, MC);
        }
        if (rz && r.abs().compareTo(new java.math.BigDecimal(Float.MAX_VALUE)) > 0)
            return Float.floatToRawIntBits(r.signum() < 0 ? -Float.MAX_VALUE : Float.MAX_VALUE);
        if (r.signum() == 0) return (op == 1 ? (nb & ~mb) : op == 0 ? (nb & mb) : (nb ^ mb)) & 0x80000000;
        return toFloatBits(r, rz, dn);
    }

    static boolean pcRel(int x) { return (x >> 12) == 0x9 || (x >> 12) == 0xD || (x & 0xFF00) == 0xC700; }

    @Override
    public void run() throws Exception {
        String[] a = getScriptArgs();
        List<Case> cases = parse(Paths.get(a[0]));
        try (PrintWriter out = new PrintWriter(Files.newBufferedWriter(Paths.get(a[1])))) {
            for (Case c : cases) runCase(c, out);
        }
        println("cases=" + cases.size() + " failures=" + failures + " report=" + a[1]);
        if (failures > 0) throw new RuntimeException(failures + " expectation(s) failed; see " + a[1]);
    }

    void runCase(Case c, PrintWriter out) throws Exception {
        EmulatorHelper emu = new EmulatorHelper(currentProgram);
        List<String> writes = new ArrayList<>();
        Map<Long, String> inputs = new TreeMap<>();
        Map<Long, Integer> ioReads = new TreeMap<>();
        Set<Long> written = new HashSet<>();
        Map<Long, Long> fin = new TreeMap<>();
        boolean[] armed = {false};
        final EmulatorHelper helper = emu;  // MemoryAccessFilter has its own 'emu' field

        emu.getEmulator().addMemoryAccessFilter(new MemoryAccessFilter() {
            @Override
            protected void processRead(AddressSpace sp, long off, int size, byte[] v) {
                if (!sp.isMemorySpace()) return;
                if (!c.ioStubs.isEmpty())
                    for (int i = 0; i < size; i++) { Byte st = c.ioStubs.get(off + i); if (st != null) v[i] = st; }
                for (Map.Entry<Long, long[]> e : c.ioCounters.entrySet()) {
                    long ca = e.getKey(); long[] cs = e.getValue();
                    if (off + size <= ca || off >= ca + cs[0]) continue;
                    cs[2] += cs[1];
                    for (int k = 0; k < cs[0]; k++) {
                        long a = ca + k;
                        if (a >= off && a < off + size) v[(int) (a - off)] = (byte) (cs[2] >> (8 * (cs[0] - 1 - k)));
                    }
                }
                if (!armed[0]) return;
                long pc = helper.getExecutionAddress().getOffset();
                if (off >= RAM_LO && off < RAM_HI) {
                    for (int i = 0; i < size; i++) {
                        long x = off + i;
                        if (!written.contains(x) && !inputs.containsKey(x))
                            inputs.put(x, String.format("pc=0x%06X val=0x%02X", pc, v[i] & 0xFF));
                    }
                } else if (off >= IO_LO) {
                    ioReads.merge(off, 1, Integer::sum);
                }
            }

            @Override
            protected void processWrite(AddressSpace sp, long off, int size, byte[] v) {
                if (!armed[0] || !sp.isMemorySpace()) return;
                for (int i = 0; i < size; i++) {
                    written.add(off + i);
                    if (off + i < STK_LO || off + i >= STK_HI) fin.put(off + i, (long) (v[i] & 0xFF));
                }
                boolean show = c.watch.isEmpty();
                for (long[] r : c.watch) if (off < r[1] && off + size > r[0]) show = true;
                if (show) {
                    long pc = helper.getExecutionAddress().getOffset();
                    writes.add(String.format("pc=0x%06X addr=0x%08X size=%d val=0x%0" + (size * 2) + "X%s", pc, off, size,
                        be(v), off < RAM_LO ? " ROM-WRITE" : ""));
                }
            }
        });

        String bootNote = "";
        for (String[] m : c.presets) emu.writeMemoryValue(toAddr(num(m[0])), (int) num(m[1]), num(m[2]));
        if (c.boot) {
            emu.writeRegister("r15", 0xFFFA0000L);
            emu.writeRegister(emu.getPCRegister(), BigInteger.valueOf(0xE8));
            int bs = 0;
            while (bs < 20000000 && emu.getExecutionAddress().getOffset() != c.bootUntil) {
                long bpc = emu.getExecutionAddress().getOffset();
                int bx = bpc < 0x200000 ? w(bpc) : 0;
                boolean bself = (bx & 0xF00C) == 0x2004 && (bx & 0x3) != 0x3 && ((bx >> 8) & 0xF) == ((bx >> 4) & 0xF);
                long bpre = bself ? emu.readRegister("r" + ((bx >> 8) & 0xF)).longValue() : 0;
                if (!emu.step(monitor)) throw new RuntimeException("boot failed: " + emu.getLastError());
                if (bself) {
                    int sz = 1 << (bx & 0x3);
                    long a = emu.readRegister("r" + ((bx >> 8) & 0xF)).longValue();
                    emu.writeMemoryValue(toAddr(a), sz, bpre & (sz == 4 ? 0xFFFFFFFFL : sz == 2 ? 0xFFFF : 0xFF));
                }
                bs++;
            }
            if (emu.getExecutionAddress().getOffset() != c.bootUntil)
                throw new RuntimeException(String.format("boot did not reach 0x%X (at 0x%X)", c.bootUntil, emu.getExecutionAddress().getOffset()));
            bootNote = " boot=" + bs;
            for (String[] m : c.presets) emu.writeMemoryValue(toAddr(num(m[0])), (int) num(m[1]), num(m[2]));
        }
        emu.writeRegister("r15", 0xFFF9F000L);
        emu.writeRegister("pr", SENTINEL);
        emu.writeRegister("sr", 0);
        emu.writeRegister("fpscr", 0x00040001L);
        for (String[] r : c.regs) emu.writeRegister(r[0], BigInteger.valueOf(num(r[1])));
        for (String[] f : c.fills) {
            byte[] buf = new byte[(int) num(f[1])];
            Arrays.fill(buf, (byte) num(f[2]));
            emu.writeMemory(toAddr(num(f[0])), buf);
        }
        for (String[] m : c.mems) emu.writeMemoryValue(toAddr(num(m[0])), (int) num(m[1]), num(m[2]));
        long sp0 = emu.readRegister("r15").longValue();
        for (String[] s : c.stackArgs) emu.writeMemoryValue(toAddr(sp0 + 4 * num(s[0])), 4, num(s[1]));
        for (int i = 0; i < c.entryFrame.size(); i++) emu.writeMemoryValue(toAddr(sp0 + 4L * i), 4, c.entryFrame.get(i));
        for (long[] pn : c.pins) if (pn[3] <= 0 && 0 < pn[4]) emu.writeMemoryValue(toAddr(pn[0]), (int) pn[1], pn[2]);
        int entryIndex = 0;
        emu.writeRegister(emu.getPCRegister(), BigInteger.valueOf(c.pc));
        armed[0] = true;

        List<String> stubbed = new ArrayList<>(), traced = new ArrayList<>();
        Set<String> calls = new LinkedHashSet<>();
        Set<String> callKeys = new HashSet<>();
        String reason = "MAXSTEPS";
        int steps = 0;
        boolean lastWasCall = false;
        long lastPc = -1;
        long entry = c.pc;
        Iterator<Long> nextCalls = c.calls.iterator();
        while (steps < c.maxSteps) {
            if (monitor.isCancelled()) { reason = "CANCELLED"; break; }
            long pc = emu.getExecutionAddress().getOffset();
            if (pc == SENTINEL && nextCalls.hasNext()) {
                entry = nextCalls.next();
                emu.writeRegister("r15", BigInteger.valueOf(sp0));
                emu.writeRegister("pr", SENTINEL);
                for (int i = 0; i < c.entryFrame.size(); i++) emu.writeMemoryValue(toAddr(sp0 + 4L * i), 4, c.entryFrame.get(i));
                entryIndex++;
                for (long[] pn : c.pins) if (pn[3] <= entryIndex && entryIndex < pn[4]) emu.writeMemoryValue(toAddr(pn[0]), (int) pn[1], pn[2]);
                emu.writeRegister(emu.getPCRegister(), BigInteger.valueOf(entry));
                lastWasCall = false;
                continue;
            }
            if (pc == SENTINEL) { reason = "RETURNED"; break; }
            if (c.logCalls.contains(pc)) {
                long pr = emu.readRegister("pr").longValue(), r4 = emu.readRegister("r4").longValue();
                calls.add(String.format("0x%06X ret=0x%06X r4=0x%X r5=0x%X r6=0x%X r7=0x%X", pc, pr, r4,
                    emu.readRegister("r5"), emu.readRegister("r6"), emu.readRegister("r7")));
                callKeys.add(pc + ":" + pr + ":" + r4);
            }
            if (c.stopAt.contains(pc)) { reason = String.format("STOPAT 0x%06X", pc); break; }
            boolean stub = c.stubs.containsKey(pc)
                || (c.noCalls && lastWasCall && !c.follow.contains(pc) && pc != entry);
            if (stub) {
                Long r0 = c.stubs.get(pc);
                if (r0 != null) emu.writeRegister("r0", r0);
                long ret = emu.readRegister("pr").longValue();
                stubbed.add(String.format("0x%06X from 0x%06X%s", pc, lastPc, r0 != null ? String.format(" r0=0x%X", r0) : ""));
                emu.writeRegister(emu.getPCRegister(), BigInteger.valueOf(ret));
                lastWasCall = false;
                continue;
            }
            if (pc >= 0x200000) { reason = String.format("PC-OUTSIDE-ROM 0x%08X", pc); break; }
            for (String[] pk : c.pokes.getOrDefault(pc, List.of())) {
                if (pk[0].equals("reg")) emu.writeRegister(pk[1], BigInteger.valueOf(num(pk[2])));
                else emu.writeMemoryValue(toAddr(num(pk[1])), (int) num(pk[2]), num(pk[3]));
            }
            int x = w(pc);
            if (delayed(x) && pcRel(w(pc + 2))) { reason = String.format("GATE delay-slot PC-relative load at 0x%06X", pc + 2); break; }
            Instruction ins = getInstructionAt(toAddr(pc));
            if (ins == null) ins = currentProgram.getListing().getInstructionAt(toAddr(pc));
            FlowType ft = ins != null ? ins.getFlowType() : null;
            lastPc = pc;
            boolean fop = (x & 0xF00C) == 0xF000;   // fadd/fsub/fmul/fdiv FRm,FRn
            int fN = (x >> 8) & 0xF, fM = (x >> 4) & 0xF;
            long fpscrV = fop ? emu.readRegister("fpscr").longValue() : 0;
            boolean fixFp = fop && (fpscrV & 0x80000) == 0 && ((fpscrV & 3) == 1 || (fpscrV & 0x40000) != 0);
            int fnb = fixFp ? emu.readRegister("fr" + fN).intValue() : 0, fmb = fixFp ? emu.readRegister("fr" + fM).intValue() : 0;
            boolean fcvt = (x & 0xF0FF) == 0xF02D;  // float FPUL,FRn
            long fpscrC = fcvt ? emu.readRegister("fpscr").longValue() : 0;
            boolean fixCvt = fcvt && (fpscrC & 0x80000) == 0 && (fpscrC & 3) == 1;
            int fpulV = fixCvt ? emu.readRegister("fpul").intValue() : 0;
            boolean selfPush = (x & 0xF00C) == 0x2004 && (x & 0x3) != 0x3 && ((x >> 8) & 0xF) == ((x >> 4) & 0xF);
            long preVal = selfPush ? emu.readRegister("r" + ((x >> 8) & 0xF)).longValue() : 0;
            if (!emu.step(monitor)) {
                reason = "ERROR " + emu.getLastError();
                break;
            }
            if (fixFp) {
                Integer fixed = fpuFix(x & 0x3, fnb, fmb, (fpscrV & 3) == 1, (fpscrV & 0x40000) != 0);
                if (fixed != null) emu.writeRegister("fr" + fN, BigInteger.valueOf(fixed & 0xFFFFFFFFL));
            }
            if (fixCvt) {
                int bits = toFloatBits(new java.math.BigDecimal(fpulV), true, (fpscrC & 0x40000) != 0);
                emu.writeRegister("fr" + ((x >> 8) & 0xF), BigInteger.valueOf(bits & 0xFFFFFFFFL));
            }
            if (selfPush) {
                int sz = 1 << (x & 0x3);   // 0x2nn4 .b, 0x2nn5 .w, 0x2nn6 .l
                long a = emu.readRegister("r" + ((x >> 8) & 0xF)).longValue();
                emu.writeMemoryValue(toAddr(a), sz, preVal & (sz == 4 ? 0xFFFFFFFFL : sz == 2 ? 0xFFFF : 0xFF));
            }
            steps++;
            if (c.stackGuard) {
                long sp = emu.readRegister("r15").longValue();
                if (sp < 0xFFF80000L || sp > 0xFFFA0000L) { reason = String.format("STACK r15=0x%X after 0x%06X", sp, pc); break; }
            }
            for (long[] r : c.trace) if (pc >= r[0] && pc < r[1]) {
                traced.add(String.format("0x%06X %-28s r0=0x%X T=%d", pc, ins != null ? ins.toString() : String.format(".word 0x%04X", x),
                    emu.readRegister("r0"), emu.readRegister("sr").longValue() & 1));
                break;
            }
            // decode-level call detection works even where the listing has no instruction
            lastWasCall = ft != null ? ft.isCall()
                : ((x >> 12) == 0xB || (x & 0xF0FF) == 0x400B || (x & 0xF0FF) == 0x0003 || (x & 0xF0FF) == 0x404B);
        }

        out.println("=== case " + c.name + String.format(" pc=0x%06X", c.pc));
        out.println("end: " + reason + " steps=" + steps + bootNote + String.format(" last=0x%06X", lastPc)
            + String.format(" at=0x%08X", emu.getExecutionAddress().getOffset()));
        StringBuilder rs = new StringBuilder("regs:");
        for (String r : new String[] {"r0", "r1", "r2", "r3", "r4", "r5", "r6", "r7", "r8", "r9", "r10", "r11",
                "r12", "r13", "r14", "r15", "pr", "sr", "gbr", "mach", "macl", "fpscr", "fpul", "fr0", "fr1"})
            rs.append(String.format(" %s=0x%X", r, emu.readRegister(r)));
        out.println(rs);
        out.println("writes (" + writes.size() + "):");
        for (String s : writes) out.println("  " + s);
        out.println("inputs (RAM read before written, " + inputs.size() + " bytes):");
        for (Map.Entry<Long, String> e : inputs.entrySet()) out.println(String.format("  0x%08X %s", e.getKey(), e.getValue()));
        out.println("io-reads (" + ioReads.size() + "):");
        for (Map.Entry<Long, Integer> e : ioReads.entrySet()) out.println(String.format("  0x%08X x%d", e.getKey(), e.getValue()));
        out.println("stubbed (" + stubbed.size() + "):");
        for (String s : stubbed) out.println("  " + s);
        if (!c.logCalls.isEmpty()) {
            out.println("calls (" + calls.size() + "):");
            for (String s : calls) out.println("  " + s);
        }
        for (long[] e : c.expectCalls) {
            boolean ok = callKeys.contains(e[0] + ":" + e[1] + ":" + e[2]);
            if (!ok) failures++;
            out.println(String.format("%s call 0x%06X ret 0x%06X r4 0x%X", ok ? "PASS" : "FAIL", e[0], e[1], e[2]));
        }
        if (!c.trace.isEmpty()) {
            out.println("trace (" + traced.size() + "):");
            for (String s : traced) out.println("  " + s);
        }
        for (long[] d : c.dumps) {
            byte[] b = emu.readMemory(toAddr(d[0]), (int) d[1]);
            StringBuilder sb = new StringBuilder(String.format("dump 0x%08X:", d[0]));
            for (byte y : b) sb.append(String.format(" %02X", y & 0xFF));
            out.println(sb);
        }
        finalWrites.put(c.name, fin);
        if (c.sameWrites != null) {
            Map<Long, Long> ref = finalWrites.get(c.sameWrites);
            if (ref == null) throw new IllegalArgumentException("samewrites: no earlier case " + c.sameWrites);
            List<String> diff = new ArrayList<>();
            Set<Long> keys = new TreeSet<>(ref.keySet()); keys.addAll(fin.keySet());
            for (long k : keys) if (!Objects.equals(ref.get(k), fin.get(k)))
                diff.add(String.format("0x%08X %s/%s", k, ref.get(k) == null ? "-" : String.format("%02X", ref.get(k)),
                    fin.get(k) == null ? "-" : String.format("%02X", fin.get(k))));
            boolean ok = diff.isEmpty();
            if (!ok) failures++;
            out.println((ok ? "PASS" : "FAIL") + " samewrites " + c.sameWrites + " (" + fin.size() + " bytes"
                + (ok ? ")" : "; differ: " + String.join(", ", diff.subList(0, Math.min(8, diff.size()))) + ")"));
        }
        if (c.expectEnd != null) {
            boolean ok = reason.startsWith(c.expectEnd);
            if (!ok) failures++;
            out.println((ok ? "PASS" : "FAIL") + " end " + c.expectEnd + " (got " + reason + ")");
        }
        for (long[] e : c.expects) {
            long got = be(emu.readMemory(toAddr(e[0]), (int) e[1]));
            if (e[3] != -1L) got &= e[3];
            boolean ok = got == e[2];
            if (!ok) failures++;
            out.println(String.format("%s mem 0x%08X/%d%s expect 0x%X got 0x%X", ok ? "PASS" : "FAIL", e[0], e[1],
                e[3] != -1L ? String.format(" mask 0x%X", e[3]) : "", e[2], got));
        }
        for (String[] e : c.expectRegs) {
            long got = emu.readRegister(e[0]).longValue(), want = num(e[1]);
            boolean ok = got == want;
            if (!ok) failures++;
            out.println(String.format("%s reg %s expect 0x%X got 0x%X", ok ? "PASS" : "FAIL", e[0], want, got));
        }
        out.println();
        out.flush();
        emu.dispose();
    }
}
