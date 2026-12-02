// Observe table-lookup calls dynamically: emulate every function from its entry and, each time
// execution reaches a lookup routine, record the call site, the descriptor in r4 and the routine.
// Finds descriptor references that are indexed or computed (S0 marks them UNRESOLVED).
// Variants per function: z (RAM 0, r4-r7 = 0) and f (RAM 0xFF, r4-r7 = 0xFFFFFFFF).
// Call site: PR - 4 when the word there is a delayed call (bsr, jsr, bsrf), else PR - 2 (jsr/n).
// Output CSV: function,variant,site,routine,descriptor,ptr8,ptr16
//   ptr8 / ptr16 = 32-bit words at descriptor + 8 and + 16 (the data pointer of a 2D / 3D descriptor)
//   when the descriptor lies in ROM; empty otherwise.
// Args: <out.csv> <maxsteps> <routine>[,<routine>...]   (hex)
// @category LF79103P
import ghidra.app.emulator.EmulatorHelper;
import ghidra.app.script.GhidraScript;
import ghidra.program.model.listing.Function;
import ghidra.program.model.listing.FunctionIterator;
import java.io.PrintWriter;
import java.math.BigInteger;
import java.nio.file.*;
import java.util.*;

public class LF79LookupObserver extends GhidraScript {
    static final long SENTINEL = 0xF0000000L;

    int w(long a) throws Exception { return getShort(toAddr(a)) & 0xFFFF; }
    long l(long a) throws Exception { return getInt(toAddr(a)) & 0xFFFFFFFFL; }

    @Override
    public void run() throws Exception {
        String[] a = getScriptArgs();
        int maxSteps = Integer.parseInt(a[1]);
        Set<Long> routines = new HashSet<>();
        for (String r : a[2].split(",")) routines.add(Long.parseLong(r.trim(), 16));
        byte[] ff = new byte[0x20000];
        Arrays.fill(ff, (byte) 0xFF);
        int n = 0, rows = 0;
        long t0 = System.currentTimeMillis();
        try (PrintWriter out = new PrintWriter(Files.newBufferedWriter(Paths.get(a[0])))) {
            out.println("function,variant,site,routine,descriptor,ptr8,ptr16");
            FunctionIterator it = currentProgram.getFunctionManager().getFunctions(true);
            while (it.hasNext()) {
                Function f = it.next();
                long entry = f.getEntryPoint().getOffset();
                if (entry >= 0x200000 || (entry >= 0x10000 && entry < 0x70000) || routines.contains(entry)) continue;
                if (monitor.isCancelled()) break;
                n++;
                for (char v : new char[] {'z', 'f'}) {
                    EmulatorHelper emu = new EmulatorHelper(currentProgram);
                    Set<String> seen = new LinkedHashSet<>();
                    try {
                        if (v == 'f') emu.writeMemory(toAddr(0xFFF80000L), ff);
                        long rv = v == 'f' ? 0xFFFFFFFFL : 0;
                        for (String r : new String[] {"r4", "r5", "r6", "r7"}) emu.writeRegister(r, BigInteger.valueOf(rv));
                        emu.writeRegister("r15", 0xFFF9F000L);
                        emu.writeRegister("pr", SENTINEL);
                        emu.writeRegister("sr", 0);
                        emu.writeRegister("fpscr", 0x00040001L);
                        emu.writeRegister(emu.getPCRegister(), BigInteger.valueOf(entry));
                        for (int s = 0; s < maxSteps; s++) {
                            long pc = emu.getExecutionAddress().getOffset();
                            if (pc == SENTINEL || pc >= 0x200000) break;
                            if (routines.contains(pc)) {
                                long pr = emu.readRegister("pr").longValue();
                                long site = pr - 2;
                                if (pr >= 4 && pr < 0x200000) {
                                    int c = w(pr - 4);
                                    if ((c >> 12) == 0xB || (c & 0xF0FF) == 0x400B || (c & 0xF0FF) == 0x0003) site = pr - 4;
                                }
                                long d = emu.readRegister("r4").longValue();
                                String p8 = "", p16 = "";
                                if (d + 20 < 0x200000) { p8 = String.format("0x%x", l(d + 8)); p16 = String.format("0x%x", l(d + 16)); }
                                seen.add(String.format("0x%x,0x%x,0x%x,%s,%s", site, pc, d, p8, p16));
                            }
                            int x = w(pc), h = x >> 12, lo = x & 0xF0FF, y = w(pc + 2);
                            boolean delayed = h == 0xA || h == 0xB || (x & 0xFF00) == 0x8D00 || (x & 0xFF00) == 0x8F00
                                || lo == 0x0023 || lo == 0x0003 || lo == 0x402B || lo == 0x400B || x == 0x000B || x == 0x002B;
                            boolean pcrel = (y >> 12) == 0x9 || (y >> 12) == 0xD || (y & 0xFF00) == 0xC700;
                            if (delayed && pcrel) break;
                            if (!emu.step(monitor)) break;
                        }
                    } catch (Exception ex) {
                        // faulting runs keep what they observed before the fault
                    } finally {
                        emu.dispose();
                    }
                    for (String s : seen) { out.printf("%s,%c,%s%n", f.getName(), v, s); rows++; }
                }
            }
        }
        println(String.format("functions=%d rows=%d seconds=%d", n, rows, (System.currentTimeMillis() - t0) / 1000));
    }
}
