// Find data/functions.csv entries that are literal-pool data, not code: an entry E is reported when a
// flow-decoded PC-relative load (mov.l @(disp,PC) or mov.w @(disp,PC)) reads a literal that covers E.
// Such an entry is a word in some function's literal pool (often a function pointer that the decoder then
// mis-took for a function start). Output CSV: entry,literal_kind,loader_pc,loader_function,literal_value
// Args: <functions.csv> <out.csv>
// @category LF79103P
import ghidra.app.script.GhidraScript;
import ghidra.program.model.listing.Function;
import ghidra.program.model.listing.Instruction;
import ghidra.program.model.listing.InstructionIterator;
import java.io.PrintWriter;
import java.nio.file.*;
import java.util.*;

public class LF79FalseEntries extends GhidraScript {
    @Override
    public void run() throws Exception {
        String[] a = getScriptArgs();
        Set<Long> entries = new TreeSet<>();
        for (String line : Files.readAllLines(Paths.get(a[0])))
            if (line.startsWith("0x")) entries.add(Long.decode(line.split(",")[0].trim()));
        // literal byte ranges read by PC-relative loads in the flow-decoded listing
        Map<Long, String[]> covers = new HashMap<>();
        InstructionIterator it = currentProgram.getListing().getInstructions(true);
        while (it.hasNext()) {
            Instruction i = it.next();
            long pc = i.getAddress().getOffset();
            if (pc >= 0x200000 || i.getLength() != 2) continue;
            int x = i.getUnsignedShort(0), op = x >> 12, d = x & 0xFF;
            long t; int size;
            if (op == 0xD) { t = ((pc + 4) & ~3L) + 4L * d; size = 4; }
            else if (op == 0x9) { t = pc + 4 + 2L * d; size = 2; }
            else continue;
            Function f = getFunctionContaining(i.getAddress());
            String fn = f == null ? "" : f.getName();
            for (long k = t; k < t + size; k += 2)
                covers.putIfAbsent(k, new String[] {size == 4 ? "mov.l" : "mov.w", String.format("0x%06x", pc), fn,
                    String.format("0x%x", size == 4 ? (getInt(toAddr(t)) & 0xFFFFFFFFL) : (getShort(toAddr(t)) & 0xFFFF))});
        }
        int n = 0;
        try (PrintWriter out = new PrintWriter(Files.newBufferedWriter(Paths.get(a[1])))) {
            out.println("entry,literal_kind,loader_pc,loader_function,literal_value");
            for (long e : entries) {
                String[] c = covers.get(e);
                if (c == null) continue;
                out.printf("0x%06x,%s,%s,%s,%s%n", e, c[0], c[1], c[2], c[3]);
                n++;
            }
        }
        println("entries=" + entries.size() + " literal_pool_entries=" + n);
    }
}
