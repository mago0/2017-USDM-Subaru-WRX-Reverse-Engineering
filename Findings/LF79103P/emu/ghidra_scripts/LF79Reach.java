// Recursive-descent reachability on Ghidra's SLEIGH decode (PseudoDisassembler, independent of the listing).
// Same rules as tools/flow_reach.py: from containing_function follow fall-through and static branch targets
// (delay slots included), do not follow calls, stop at returns / computed jumps / undecodable words.
// Args: <pairs.csv (entry,containing_function)> <out.csv>
// Output: entry,containing_function,reached,from,decoded
// @category LF79103P
import ghidra.app.script.GhidraScript;
import ghidra.app.util.PseudoDisassembler;
import ghidra.program.model.listing.Instruction;
import ghidra.program.model.symbol.FlowType;
import ghidra.program.model.address.Address;
import java.io.PrintWriter;
import java.nio.file.*;
import java.util.*;

public class LF79Reach extends GhidraScript {
    PseudoDisassembler pd;

    Instruction dec(long a) {
        try { return pd.disassemble(toAddr(a)); } catch (Exception e) { return null; }
    }

    @Override
    public void run() throws Exception {
        String[] a = getScriptArgs();
        pd = new PseudoDisassembler(currentProgram);
        List<String> lines = Files.readAllLines(Paths.get(a[0]));
        try (PrintWriter out = new PrintWriter(Files.newBufferedWriter(Paths.get(a[1])))) {
            out.println("entry,containing_function,reached,from,decoded");
            for (String line : lines) {
                if (!line.startsWith("0x")) continue;
                String[] f = line.split(",");
                long e = Long.decode(f[0].trim()), c = Long.decode(f[1].trim());
                Map<Long, Long> seen = new HashMap<>();
                Deque<long[]> work = new ArrayDeque<>();
                work.push(new long[] {c, -1});
                while (!work.isEmpty() && seen.size() < 20000) {
                    long[] it = work.pop();
                    long pc = it[0];
                    if (seen.containsKey(pc) || pc >= 0x200000 || (pc >= 0x10000 && pc < 0x70000)) continue;
                    Instruction ins = dec(pc);
                    if (ins == null) continue;
                    seen.put(pc, it[1]);
                    FlowType ft = ins.getFlowType();
                    int slots = ins.getDelaySlotDepth();
                    long next = pc + ins.getLength();
                    if (slots > 0 && dec(next) != null && !seen.containsKey(next)) { seen.put(next, pc); next = next + 2; }
                    if (ft.isCall()) { work.push(new long[] {next, pc}); continue; }
                    if (ft.isTerminal() || ft.isComputed()) continue;
                    for (Address t : ins.getFlows()) work.push(new long[] {t.getOffset(), pc});
                    if (!ft.isJump() || ft.isConditional()) work.push(new long[] {next, pc});
                }
                Long frm = seen.get(e);
                out.printf("0x%x,0x%x,%s,%s,%d%n", e, c, seen.containsKey(e) ? "yes" : "no",
                    frm == null || frm < 0 ? "" : String.format("0x%x", frm), seen.size());
            }
        }
        println("done");
    }
}
