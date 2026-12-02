// Post-import setup for the LF79103P ROM: verify the imported bytes match the stock image,
// add on-chip RAM and peripheral blocks, then disassemble and create functions from the
// catalogued starts (data/functions.csv). No auto-analysis: flow follows from the seeds only.
// Args: <functions.csv> <expected sha256 of the 2 MiB image>
// @category LF79103P
import ghidra.app.script.GhidraScript;
import ghidra.program.model.address.Address;
import ghidra.program.model.mem.Memory;
import ghidra.program.model.mem.MemoryBlock;
import java.nio.file.*;
import java.security.MessageDigest;
import java.util.*;

public class LF79Import extends GhidraScript {
    static final long ROM_SIZE = 0x200000;

    @Override
    public void run() throws Exception {
        String[] a = getScriptArgs();
        Path csv = Paths.get(a[0]);
        String expect = a[1];
        Memory mem = currentProgram.getMemory();

        byte[] img = new byte[(int) ROM_SIZE];
        mem.getBytes(toAddr(0), img);
        StringBuilder hex = new StringBuilder();
        for (byte b : MessageDigest.getInstance("SHA-256").digest(img)) hex.append(String.format("%02x", b));
        if (!hex.toString().equals(expect)) throw new RuntimeException("imported image hash mismatch: " + hex);
        println("image sha256 OK " + hex);

        MemoryBlock rom = mem.getBlock(toAddr(0));
        rom.setName("ROM"); rom.setWrite(false); rom.setExecute(true);
        MemoryBlock ram = mem.createInitializedBlock("RAM", toAddr(0xFFF80000L), 0x20000, (byte) 0, monitor, false);
        ram.setRead(true); ram.setWrite(true); ram.setExecute(false);
        MemoryBlock io = mem.createInitializedBlock("IO", toAddr(0xFFFE0000L), 0x20000, (byte) 0, monitor, false);
        io.setRead(true); io.setWrite(true); io.setVolatile(true);

        List<Address> seeds = new ArrayList<>();
        for (String line : Files.readAllLines(csv)) {
            if (line.startsWith("address")) continue;
            seeds.add(toAddr(Long.decode(line.split(",")[0].trim())));
        }
        int dis = 0, fn = 0;
        for (Address s : seeds) {
            if (monitor.isCancelled()) break;
            if (getInstructionAt(s) == null && disassemble(s)) dis++;
        }
        for (Address s : seeds) {
            if (getFunctionAt(s) == null && getInstructionAt(s) != null && createFunction(s, null) != null) fn++;
        }
        println(String.format("seeds=%d disassembled=%d functions=%d instructions=%d",
            seeds.size(), dis, fn, currentProgram.getListing().getNumInstructions()));
    }
}
