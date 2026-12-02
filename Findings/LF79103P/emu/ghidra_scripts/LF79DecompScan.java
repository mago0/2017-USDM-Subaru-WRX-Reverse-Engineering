// Decompile functions and report every C line that names a target address.
// Finds writers whose address the decompiler folds to a constant (GBR set in the same function,
// movi20 + displacement, pointer arithmetic on constants) that byte-pattern scans miss.
// Args: <out.txt> <shard index> <shard count> <target>[,<target>...]
//   targets: hex addresses without 0x (e.g. fff8ae6e); matched case-insensitively in the C text,
//   both as written and as Ghidra's DAT_/PTR_ labels.
// Output: one block per function that mentions a target: "== FUN_xxxxxxxx" then matching lines.
// Summary line: functions, decompiled, failed, hits.
// @category LF79103P
import ghidra.app.decompiler.DecompInterface;
import ghidra.app.decompiler.DecompileOptions;
import ghidra.app.decompiler.DecompileResults;
import ghidra.app.script.GhidraScript;
import ghidra.program.model.listing.Function;
import ghidra.program.model.listing.FunctionIterator;
import java.io.PrintWriter;
import java.nio.file.*;
import java.util.*;

public class LF79DecompScan extends GhidraScript {
    @Override
    public void run() throws Exception {
        String[] a = getScriptArgs();
        int shard = Integer.parseInt(a[1]), shards = Integer.parseInt(a[2]);
        List<String> targets = new ArrayList<>();
        for (String t : a[3].split(",")) targets.add(t.trim().toLowerCase());

        DecompInterface di = new DecompInterface();
        di.setOptions(new DecompileOptions());
        di.toggleCCode(true);
        if (!di.openProgram(currentProgram)) throw new RuntimeException("decompiler: " + di.getLastMessage());

        int n = 0, ok = 0, failed = 0, hits = 0;
        long t0 = System.currentTimeMillis();
        try (PrintWriter out = new PrintWriter(Files.newBufferedWriter(Paths.get(a[0])))) {
            FunctionIterator it = currentProgram.getFunctionManager().getFunctions(true);
            int idx = 0;
            while (it.hasNext()) {
                Function f = it.next();
                if (idx++ % shards != shard) continue;
                if (monitor.isCancelled()) break;
                n++;
                if (n % 500 == 0) println(String.format("progress %d fns, %d s", n, (System.currentTimeMillis() - t0) / 1000));
                DecompileResults r = di.decompileFunction(f, 60, monitor);
                if (r == null || !r.decompileCompleted() || r.getDecompiledFunction() == null) {
                    failed++;
                    out.println("!! FAILED " + f.getName() + " " + (r == null ? "" : r.getErrorMessage()).replace('\n', ' '));
                    continue;
                }
                ok++;
                String c = r.getDecompiledFunction().getC();
                String lc = c.toLowerCase();
                boolean any = false;
                for (String t : targets) if (lc.contains(t)) { any = true; break; }
                if (!any) continue;
                hits++;
                out.println("== " + f.getName() + " @" + f.getEntryPoint());
                for (String line : c.split("\n")) {
                    String l = line.toLowerCase();
                    for (String t : targets) if (l.contains(t)) { out.println("   " + line.trim()); break; }
                }
                out.flush();
            }
            out.println(String.format("## functions=%d decompiled=%d failed=%d hits=%d seconds=%d", n, ok, failed, hits,
                (System.currentTimeMillis() - t0) / 1000));
        }
        di.dispose();
    }
}
