// Resolve every delay-slot PC-relative load flagged by tools/delay_slot_screen.py.
// For each flagged (branch, slot) pair it records:
//   reached   - Ghidra's flow-following disassembly (seeded from data/functions.csv) decoded both
//               words as instructions; NO means the linear sweep hit a literal pool, not code
//   slotrel   - literal address with PC = slot + 4 (normal rule; what superh.sinc computes)
//   destrel   - literal address with PC = branch destination + 2 (rule from the SH-2A manual text),
//               only for branches whose destination is static (bra, bsr, bt/s, bf/s)
//   *_kind    - what Ghidra's listing holds at that address: DATA (not inside any instruction),
//               CODE (inside a decoded instruction), or OOR (outside the 2 MiB image)
//   slotrel_refs - other instructions that load the same literal (shared literal pool evidence)
//   pool_refs - PC-relative loads elsewhere whose literal covers the flagged branch or slot word;
//               nonzero means the "branch" is literal-pool data that only decodes as a branch
// Verdict (first match). The first three mean the flagged pair is not a delayed branch at all:
//   POOL            pool_refs > 0
//   SH2A_32BIT_TAIL the "branch" word is the second word of a 32-bit SH-2A instruction (previous word
//                   0x3nm9 bit-manipulation, 0x3nm1 mov.x disp12, or nonzero 0x0nm0/0x0nm1 movi20/movi20s);
//                   delay_slot_screen.py only skips 0x3nm1 and movi20
//   PTR_TABLE       the aligned 32-bit word holding the "branch" is in a run of at least 3 consecutive
//                   aligned pointer words (ROM < 0x200000, RAM 0xFFF80000-0xFFF9FFFF, IO >= 0xFFFE0000)
//   SLOTREL_BOTH    real-looking flow; slotrel is DATA and destrel is CODE: only the slot-relative
//                   rule (Ghidra's) reads a literal
//   SLOTREL_ONLY    real-looking flow; destination is dynamic and slotrel is DATA
//   MANUAL          anything else (blocks emulation of the owning function until reviewed)
// Args: <delay_slot_screen.txt> <out.csv>
// @category LF79103P
import ghidra.app.script.GhidraScript;
import ghidra.program.model.address.Address;
import ghidra.program.model.listing.*;
import java.io.PrintWriter;
import java.nio.file.*;
import java.util.regex.*;

public class LF79DelaySlots extends GhidraScript {
    static final Pattern P = Pattern.compile(
        "BLOCKED\\s+FUN_(\\w+): (\\S+) @0x(\\w+) -> delay-slot (\\S+) @\\(disp,PC\\) @0x(\\w+) \\(word (\\w+)\\)");

    int w(long a) throws Exception { return getShort(toAddr(a)) & 0xFFFF; }
    long l(long a) throws Exception { return getInt(toAddr(a)) & 0xFFFFFFFFL; }

    String kind(long a) {
        if (a < 0 || a >= 0x200000) return "OOR";
        Address x = toAddr(a);
        return currentProgram.getListing().getInstructionContaining(x) != null ? "CODE" : "DATA";
    }

    static boolean isPtr(long v) {
        return v < 0x200000L || (v >= 0xFFF80000L && v < 0xFFFA0000L) || v >= 0xFFFE0000L;
    }

    long ea(String ins, long pc, int disp) {
        // pc is the value the CPU uses as "PC" for this load
        if (ins.equals("mov.w")) return pc + disp * 2L;
        return (pc & ~3L) + disp * 4L;  // mov.l, mova
    }

    String val(String ins, long a) throws Exception {
        if (a < 0 || a >= 0x200000) return "";
        if (ins.equals("mov.w")) return String.format("0x%04X", w(a));
        if (ins.equals("mova")) return "";
        return String.format("0x%08X", l(a));
    }

    Long staticDest(String br, long b) throws Exception {
        int x = w(b);
        if (br.equals("bra") || br.equals("bsr")) {
            int d = x & 0xFFF; if ((d & 0x800) != 0) d -= 0x1000;
            return b + 4 + 2L * d;
        }
        if (br.equals("bt/s") || br.equals("bf/s")) {
            int d = x & 0xFF; if ((d & 0x80) != 0) d -= 0x100;
            return b + 4 + 2L * d;
        }
        return null;
    }

    // literal address -> PC-relative loads (mov.w/mov.l @(disp,PC)) that read it, over every
    // flow-decoded instruction. Built from the raw encoding: -noanalysis leaves no operand references.
    java.util.Map<Long, java.util.List<Long>> lits = new java.util.HashMap<>();
    void buildLiterals() throws Exception {
        InstructionIterator it = currentProgram.getListing().getInstructions(true);
        while (it.hasNext()) {
            Instruction i = it.next();
            long a = i.getAddress().getOffset();
            if (a >= 0x200000 || i.getLength() != 2) continue;
            int x = i.getUnsignedShort(0), op = x >> 12, d = x & 0xFF;
            long t;
            if (op == 0x9) t = a + 4 + 2L * d;
            else if (op == 0xD) t = ((a + 4) & ~3L) + 4L * d;
            else continue;
            lits.computeIfAbsent(t, k -> new java.util.ArrayList<>()).add(a);
        }
    }
    // loads whose literal covers word a (as a word, or inside an aligned long)
    java.util.List<Long> poolRefs(long a) {
        java.util.List<Long> r = new java.util.ArrayList<>();
        r.addAll(lits.getOrDefault(a, java.util.List.of()));
        if ((a & ~3L) != a) r.addAll(lits.getOrDefault(a & ~3L, java.util.List.of()));
        return r;
    }

    @Override
    public void run() throws Exception {
        String[] args = getScriptArgs();
        buildLiterals();
        println("literal targets=" + lits.size());
        String[] names = {"POOL", "SH2A_32BIT_TAIL", "PTR_TABLE", "SLOTREL_BOTH", "SLOTREL_ONLY", "MANUAL"};
        int[] tally = new int[names.length];
        try (PrintWriter out = new PrintWriter(Files.newBufferedWriter(Paths.get(args[1])))) {
            out.println("function,branch,branch_addr,slot_addr,slot_word,insn,reached,dest,"
                + "slotrel_addr,slotrel_kind,slotrel_value,slotrel_refs,pool_refs,pool_from,destrel_addr,destrel_kind,destrel_value,verdict");
            for (String line : Files.readAllLines(Paths.get(args[0]))) {
                Matcher m = P.matcher(line);
                if (!m.find()) continue;
                String fn = m.group(1), br = m.group(2), ins = m.group(4);
                long b = Long.parseLong(m.group(3), 16), s = Long.parseLong(m.group(5), 16);
                int word = Integer.parseInt(m.group(6), 16), disp = word & 0xFF;
                Listing L = currentProgram.getListing();
                Instruction ib = L.getInstructionAt(toAddr(b)), is = L.getInstructionAt(toAddr(s));
                boolean reached = ib != null && is != null && ib.getDelaySlotDepth() > 0;

                long sr = ea(ins, s + 4, disp);
                String srK = kind(sr);
                int refs = 0;
                for (long f : lits.getOrDefault(sr, java.util.List.of())) if (f != s) refs++;
                Long dest = staticDest(br, b);
                String drA = "", drK = "", drV = "";
                if (dest != null) {
                    long dr = ea(ins, dest + 2, disp);
                    drA = String.format("0x%06X", dr); drK = kind(dr); drV = val(ins, dr);
                }
                java.util.List<Long> pr = new java.util.ArrayList<>(poolRefs(b));
                pr.addAll(poolRefs(s));
                pr.removeIf(f -> f == s);
                int pool = pr.size();
                String poolFrom = pr.isEmpty() ? "" : String.format("0x%06X", pr.get(0));
                int prev = w(b - 2);
                boolean tail32 = (prev & 0xF00F) == 0x3009 || (prev & 0xF00F) == 0x3001
                    || (prev != 0 && ((prev & 0xF00F) == 0x0000 || (prev & 0xF00F) == 0x0001));
                long al = b & ~3L;
                boolean ptrTable = false;
                for (long st = al - 8; st <= al; st += 4)
                    if (isPtr(l(st)) && isPtr(l(st + 4)) && isPtr(l(st + 8))) ptrTable = true;
                int v;
                if (pool > 0) v = 0;
                else if (tail32) v = 1;
                else if (ptrTable) v = 2;
                else if (reached && srK.equals("DATA") && dest != null && drK.equals("CODE")) v = 3;
                else if (reached && srK.equals("DATA") && dest == null) v = 4;
                else v = 5;
                tally[v]++;
                out.printf("FUN_%s,%s,0x%06X,0x%06X,0x%04X,%s,%s,%s,0x%06X,%s,%s,%d,%d,%s,%s,%s,%s,%s%n",
                    fn, br, b, s, word, ins, reached ? "YES" : "NO",
                    dest == null ? "" : String.format("0x%06X", dest),
                    sr, srK, val(ins, sr), refs, pool, poolFrom, drA, drK, drV, names[v]);
            }
        }
        for (int i = 0; i < names.length; i++) println(names[i] + "=" + tally[i]);
    }
}
