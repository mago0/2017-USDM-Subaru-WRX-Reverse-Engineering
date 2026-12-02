// Create functions at uncatalogued prologues so that decompiler scans also cover code that
// data/functions.csv misses (e.g. the CAM parent at 0x16203C). Run with run_headless.sh script-rw.
// A candidate is a 2-aligned address in a code band, not inside any decoded instruction, whose word
// is movmu.l Rm,@-r15 (0x4mF0) or sts.l pr,@-r15 (0x4F22). It is kept when Ghidra disassembles it
// and createFunction succeeds; flow then follows from it as for the catalogued seeds.
// Code bands: 0x74-0x10000 and 0x70000-0x1F0000 (calibration 0x10000-0x6FFFF and the live vector
// table at 0x1F0000 are excluded), and 0x1F0800-0x200000.
// Args: <out.txt>   (one line per created function; summary at the end)
// @category LF79103P
import ghidra.app.script.GhidraScript;
import ghidra.program.model.address.Address;
import ghidra.program.model.listing.Function;
import java.io.PrintWriter;
import java.nio.file.*;

public class LF79AddFunctions extends GhidraScript {
    static final long[][] BANDS = {{0x74, 0x10000}, {0x70000, 0x1F0000}, {0x1F0800, 0x200000}};

    @Override
    public void run() throws Exception {
        int cand = 0, made = 0;
        try (PrintWriter out = new PrintWriter(Files.newBufferedWriter(Paths.get(getScriptArgs()[0])))) {
            for (long[] band : BANDS) {
                for (long a = band[0]; a < band[1]; a += 2) {
                    if (monitor.isCancelled()) return;
                    Address ad = toAddr(a);
                    if (currentProgram.getListing().getInstructionContaining(ad) != null) continue;
                    int x = getShort(ad) & 0xFFFF;
                    if (!((x & 0xF0FF) == 0x40F0 || x == 0x4F22)) continue;
                    cand++;
                    if (!disassemble(ad)) continue;
                    Function f = getFunctionAt(ad);
                    if (f == null) f = createFunction(ad, null);
                    if (f != null) { made++; out.printf("0x%06x%n", a); }
                }
            }
            out.printf("## candidates=%d created=%d functions_total=%d%n", cand, made,
                currentProgram.getFunctionManager().getFunctionCount());
        }
        println("candidates=" + cand + " created=" + made);
    }
}
