// Export Ghidra's decode of address ranges for comparison with Capstone (tools/cross_decode.py).
// Each range is decoded linearly with the SLEIGH SH-2A spec (not the listing), so the comparison
// covers exactly the bytes both tools are given.
// Args: <out.tsv> <start-end> [<start-end> ...]   (hex, end exclusive)
// Output rows: addr<TAB>length<TAB>mnemonic<TAB>full text   (".word" when SLEIGH has no decode)
// @category LF79103P
import ghidra.app.script.GhidraScript;
import ghidra.program.model.address.Address;
import ghidra.program.model.listing.Instruction;
import ghidra.app.util.PseudoDisassembler;
import java.io.PrintWriter;
import java.nio.file.*;

public class LF79Listing extends GhidraScript {
    @Override
    public void run() throws Exception {
        String[] a = getScriptArgs();
        PseudoDisassembler pd = new PseudoDisassembler(currentProgram);
        try (PrintWriter out = new PrintWriter(Files.newBufferedWriter(Paths.get(a[0])))) {
            for (int i = 1; i < a.length; i++) {
                String[] r = a[i].split("-");
                long s = Long.parseLong(r[0], 16), e = Long.parseLong(r[1], 16);
                long p = s;
                while (p < e) {
                    Address ad = toAddr(p);
                    Instruction ins = null;
                    try { ins = pd.disassemble(ad); } catch (Exception ex) { ins = null; }
                    if (ins == null) {
                        out.printf("%06x\t2\t.word\t%04x%n", p, getShort(ad) & 0xFFFF);
                        p += 2; continue;
                    }
                    out.printf("%06x\t%d\t%s\t%s%n", p, ins.getLength(), ins.getMnemonicString().toLowerCase(),
                        ins.toString().toLowerCase());
                    p += ins.getLength();
                }
            }
        }
        println("wrote " + a[0]);
    }
}
