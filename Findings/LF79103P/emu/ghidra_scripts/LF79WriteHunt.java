// Dynamic write hunt: emulate every function from its entry and report any store that sets a
// target bit. Catches pointer-relative and table-driven writers that decompiler scans cannot fold.
// Each function is run in three variants, target bytes always starting at 0:
//   z  RAM 0, r4-r7 = 0
//   f  RAM 0xFF, r4-r7 = 0xFFFFFFFF
//   p  RAM 0, r4-r7 = address of the first target (catches "*param |= mask")
// Calls are followed; each run stops at RETURNED, an error, PC outside ROM, a delay-slot gate hit,
// or maxsteps. A hit is not proof of a real writer in the running firmware; it names a store site
// to read in the disassembly.
// Args: <out.txt> <shard> <shards> <maxsteps> <addr:mask>[,<addr:mask>...]   (hex)
// @category LF79103P
import ghidra.app.emulator.EmulatorHelper;
import ghidra.app.emulator.MemoryAccessFilter;
import ghidra.app.script.GhidraScript;
import ghidra.program.model.address.AddressSpace;
import ghidra.program.model.listing.Function;
import ghidra.program.model.listing.FunctionIterator;
import java.io.PrintWriter;
import java.math.BigInteger;
import java.nio.file.*;
import java.util.*;

public class LF79WriteHunt extends GhidraScript {
    static final long SENTINEL = 0xF0000000L;

    int w(long a) throws Exception { return getShort(toAddr(a)) & 0xFFFF; }

    @Override
    public void run() throws Exception {
        String[] a = getScriptArgs();
        int shard = Integer.parseInt(a[1]), shards = Integer.parseInt(a[2]), maxSteps = Integer.parseInt(a[3]);
        long[] tAddr; int[] tMask;
        String[] ts = a[4].split(",");
        tAddr = new long[ts.length]; tMask = new int[ts.length];
        for (int i = 0; i < ts.length; i++) {
            String[] p = ts[i].split(":");
            tAddr[i] = Long.parseLong(p[0], 16); tMask[i] = Integer.parseInt(p[1], 16);
        }
        byte[] ff = new byte[0x20000];
        Arrays.fill(ff, (byte) 0xFF);
        int n = 0, runs = 0, hits = 0;
        long t0 = System.currentTimeMillis();
        try (PrintWriter out = new PrintWriter(Files.newBufferedWriter(Paths.get(a[0])))) {
            FunctionIterator it = currentProgram.getFunctionManager().getFunctions(true);
            int idx = 0;
            while (it.hasNext()) {
                Function f = it.next();
                if (idx++ % shards != shard) continue;
                long entry = f.getEntryPoint().getOffset();
                if (entry >= 0x200000 || (entry >= 0x10000 && entry < 0x70000)) continue;
                if (monitor.isCancelled()) break;
                n++;
                if (n % 1000 == 0) println(String.format("progress %d fns, %d s", n, (System.currentTimeMillis() - t0) / 1000));
                for (char v : new char[] {'z', 'f', 'p'}) {
                    runs++;
                    EmulatorHelper emu = new EmulatorHelper(currentProgram);
                    final EmulatorHelper helper = emu;
                    final List<String> found = new ArrayList<>();
                    try {
                        if (v == 'f') emu.writeMemory(toAddr(0xFFF80000L), ff);
                        for (long ta : tAddr) emu.writeMemoryValue(toAddr(ta), 1, 0);
                        long rv = v == 'f' ? 0xFFFFFFFFL : v == 'p' ? tAddr[0] : 0;
                        for (String r : new String[] {"r4", "r5", "r6", "r7"}) emu.writeRegister(r, BigInteger.valueOf(rv));
                        emu.writeRegister("r15", 0xFFF9F000L);
                        emu.writeRegister("pr", SENTINEL);
                        emu.writeRegister("sr", 0);
                        emu.writeRegister("fpscr", 0x00040001L);
                        emu.writeRegister(emu.getPCRegister(), BigInteger.valueOf(entry));
                        emu.getEmulator().addMemoryAccessFilter(new MemoryAccessFilter() {
                            @Override protected void processRead(AddressSpace sp, long off, int size, byte[] val) {}
                            @Override protected void processWrite(AddressSpace sp, long off, int size, byte[] val) {
                                for (int i = 0; i < tAddr.length; i++) {
                                    long ta = tAddr[i];
                                    if (ta < off || ta >= off + size) continue;
                                    int b = val[(int) (ta - off)] & 0xFF;
                                    if ((b & tMask[i]) != 0)
                                        found.add(String.format("target=0x%08X val=0x%02X pc=0x%06X size=%d", ta, b,
                                            helper.getExecutionAddress().getOffset(), size));
                                }
                            }
                        });
                        String end = "MAXSTEPS";
                        for (int s = 0; s < maxSteps; s++) {
                            long pc = emu.getExecutionAddress().getOffset();
                            if (pc == SENTINEL) { end = "RETURNED"; break; }
                            if (pc >= 0x200000) { end = "PC-OUTSIDE-ROM"; break; }
                            int x = w(pc);
                            int h = x >> 12, lo = x & 0xF0FF, y = w(pc + 2);
                            boolean delayed = h == 0xA || h == 0xB || (x & 0xFF00) == 0x8D00 || (x & 0xFF00) == 0x8F00
                                || lo == 0x0023 || lo == 0x0003 || lo == 0x402B || lo == 0x400B || x == 0x000B || x == 0x002B;
                            boolean pcrel = (y >> 12) == 0x9 || (y >> 12) == 0xD || (y & 0xFF00) == 0xC700;
                            if (delayed && pcrel) { end = "GATE"; break; }
                            if (!emu.step(monitor)) { end = "ERROR"; break; }
                        }
                        if (!found.isEmpty()) {
                            hits++;
                            for (String s : new LinkedHashSet<>(found))
                                out.printf("HIT %s variant=%c end=%s %s%n", f.getName(), v, end, s);
                            out.flush();
                        }
                    } catch (Exception ex) {
                        // a run that faults is skipped; the hunt is a search, not a proof
                    } finally {
                        emu.dispose();
                    }
                }
            }
            out.printf("## functions=%d runs=%d hit_runs=%d seconds=%d%n", n, runs, hits, (System.currentTimeMillis() - t0) / 1000);
        }
    }
}
