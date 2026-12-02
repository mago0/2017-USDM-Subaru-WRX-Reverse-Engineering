// Print Ghidra's function body (min, max+1) for functions containing the given addresses.
// functions.csv records only starts; its "next start" is not always the end of the body.
// Args: <hex addr> [<hex addr> ...]
// @category LF79103P
import ghidra.app.script.GhidraScript;
import ghidra.program.model.listing.Function;

public class LF79FuncBounds extends GhidraScript {
    @Override
    public void run() throws Exception {
        for (String s : getScriptArgs()) {
            Function f = getFunctionContaining(toAddr(Long.parseLong(s, 16)));
            if (f == null) { println("BOUNDS " + s + " none"); continue; }
            println(String.format("BOUNDS %s %s %x-%x", s, f.getName(), f.getBody().getMinAddress().getOffset(),
                f.getBody().getMaxAddress().getOffset() + 1));
        }
    }
}
