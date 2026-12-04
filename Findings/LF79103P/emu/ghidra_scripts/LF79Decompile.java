// Write the decompiled C of the functions at the given entry addresses.
// Args: <out.c> <hex addr> [<hex addr> ...]
// @category LF79103P
import ghidra.app.decompiler.DecompInterface;
import ghidra.app.decompiler.DecompileOptions;
import ghidra.app.decompiler.DecompileResults;
import ghidra.app.script.GhidraScript;
import ghidra.program.model.listing.Function;
import java.io.PrintWriter;
import java.nio.file.*;

public class LF79Decompile extends GhidraScript {
    @Override
    public void run() throws Exception {
        String[] a = getScriptArgs();
        DecompInterface di = new DecompInterface();
        di.setOptions(new DecompileOptions());
        di.toggleCCode(true);
        di.openProgram(currentProgram);
        try (PrintWriter out = new PrintWriter(Files.newBufferedWriter(Paths.get(a[0])))) {
            for (int i = 1; i < a.length; i++) {
                Function f = getFunctionContaining(toAddr(Long.parseLong(a[i], 16)));
                if (f == null) { out.println("// no function at " + a[i]); continue; }
                DecompileResults r = di.decompileFunction(f, 120, monitor);
                out.println("// ===== " + f.getName() + " @" + f.getEntryPoint());
                out.println(r.decompileCompleted() ? r.getDecompiledFunction().getC() : "// FAILED " + r.getErrorMessage());
            }
        }
        di.dispose();
    }
}
