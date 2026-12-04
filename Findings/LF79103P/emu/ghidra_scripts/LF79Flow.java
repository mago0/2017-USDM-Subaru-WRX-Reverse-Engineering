// Per-seed recursive-descent body on Ghidra's SLEIGH decode (PseudoDisassembler, independent of the listing).
// Same rules as LF79Reach.java and tools/find_missing_functions.py: follow fall-through and static branch targets
// (delay slots included), do not follow calls, stop at returns / computed jumps; an undecodable word on the flow
// is reported as BAD. Used to require Ghidra + Capstone agreement on candidate function bodies.
// Args: <seeds.txt (one 0x address per line)> <out.csv>
// Output lines: seed,addr,len,mnemonic   or   seed,BAD,addr
// @category LF79103P
import ghidra.app.script.GhidraScript;
import ghidra.app.util.PseudoDisassembler;
import ghidra.program.model.listing.Instruction;
import ghidra.program.model.symbol.FlowType;
import ghidra.program.model.address.Address;
import java.io.PrintWriter;
import java.nio.file.*;
import java.util.*;

public class LF79Flow extends GhidraScript {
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
            for (String line : lines) {
                line = line.trim();
                if (!line.startsWith("0x")) continue;
                long s = Long.decode(line);
                TreeMap<Long, Instruction> seen = new TreeMap<>();
                Set<Long> bad = new TreeSet<>();
                Deque<Long> work = new ArrayDeque<>();
                work.push(s);
                while (!work.isEmpty() && seen.size() < 20000) {
                    long pc = work.pop();
                    if (seen.containsKey(pc) || pc >= 0x200000 || (pc >= 0x10000 && pc < 0x70000)) continue;
                    Instruction ins = dec(pc);
                    if (ins == null) { bad.add(pc); continue; }
                    seen.put(pc, ins);
                    FlowType ft = ins.getFlowType();
                    long next = pc + ins.getLength();
                    if (ins.getDelaySlotDepth() > 0) {
                        Instruction sl = dec(next);
                        if (sl == null) bad.add(next); else seen.putIfAbsent(next, sl);
                        next += 2;
                    }
                    if (ft.isCall()) { work.push(next); continue; }
                    if (ft.isTerminal() || ft.isComputed()) continue;
                    for (Address t : ins.getFlows()) work.push(t.getOffset());
                    if (!ft.isJump() || ft.isConditional()) work.push(next);
                }
                for (Map.Entry<Long, Instruction> e : seen.entrySet())
                    out.printf("0x%x,0x%x,%d,%s%n", s, e.getKey(), e.getValue().getLength(),
                        e.getValue().getMnemonicString().toLowerCase());
                for (long b : bad) out.printf("0x%x,BAD,0x%x%n", s, b);
            }
        }
        println("done");
    }
}
