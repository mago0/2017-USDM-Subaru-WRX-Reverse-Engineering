// Observe chosen instruction sites dynamically (S0 harness requests: TARGET_UNKNOWN, ARRAY_MEMBER).
// Every function is emulated from its entry in two variants (z: RAM 0, r4-r7 = 0; f: RAM 0xFF,
// r4-r7 = 0xFFFFFFFF). When execution reaches a listed site, the site instruction is stepped (a call
// steps together with its delay slot) and the next PC and r4-r7 are recorded. For a call site the next
// PC is the call target and r4 is the descriptor as the callee sees it (delay-slot loads included).
// Output CSV: function,variant,site,next_pc,r4,r5,r6,r7
// Args: <out.csv> <maxsteps> <site>[,<site>...]   (hex)
// @category LF79103P
import ghidra.app.emulator.EmulatorHelper;
import ghidra.app.script.GhidraScript;
import ghidra.program.model.listing.Function;
import ghidra.program.model.listing.FunctionIterator;
import java.io.PrintWriter;
import java.math.BigInteger;
import java.nio.file.*;
import java.util.*;

public class LF79SiteObserver extends GhidraScript {
    static final long SENTINEL = 0xF0000000L;

    int w(long a) throws Exception { return getShort(toAddr(a)) & 0xFFFF; }

    @Override
    public void run() throws Exception {
        String[] a = getScriptArgs();
        int maxSteps = Integer.parseInt(a[1]);
        Set<Long> sites = new HashSet<>();
        for (String s : a[2].split(",")) if (!s.isBlank()) sites.add(Long.parseLong(s.trim(), 16));
        byte[] ff = new byte[0x20000];
        Arrays.fill(ff, (byte) 0xFF);
        int n = 0, rows = 0;
        long t0 = System.currentTimeMillis();
        try (PrintWriter out = new PrintWriter(Files.newBufferedWriter(Paths.get(a[0])))) {
            out.println("function,variant,site,next_pc,r4,r5,r6,r7");
            FunctionIterator it = currentProgram.getFunctionManager().getFunctions(true);
            while (it.hasNext()) {
                Function f = it.next();
                long entry = f.getEntryPoint().getOffset();
                if (entry >= 0x200000 || (entry >= 0x10000 && entry < 0x70000)) continue;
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
                            int x = w(pc), h = x >> 12, lo = x & 0xF0FF, y = w(pc + 2);
                            boolean delayed = h == 0xA || h == 0xB || (x & 0xFF00) == 0x8D00 || (x & 0xFF00) == 0x8F00
                                || lo == 0x0023 || lo == 0x0003 || lo == 0x402B || lo == 0x400B || x == 0x000B || x == 0x002B;
                            boolean pcrel = (y >> 12) == 0x9 || (y >> 12) == 0xD || (y & 0xFF00) == 0xC700;
                            if (delayed && pcrel) break;
                            if (!emu.step(monitor)) break;
                            if (sites.contains(pc)) {
                                seen.add(String.format("0x%x,0x%x,0x%x,0x%x,0x%x,0x%x", pc,
                                    emu.getExecutionAddress().getOffset(), emu.readRegister("r4"), emu.readRegister("r5"),
                                    emu.readRegister("r6"), emu.readRegister("r7")));
                            }
                        }
                    } catch (Exception ex) {
                        // keep what was observed before a fault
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
