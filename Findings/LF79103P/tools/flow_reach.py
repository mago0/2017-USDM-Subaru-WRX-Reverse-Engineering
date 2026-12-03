#!/usr/bin/env python3
"""Recursive-descent reachability with Capstone (SH-2A + FPU, big-endian).

Usage: ROM=<bin> flow_reach.py <pairs.csv> <out.csv>
pairs.csv columns: entry,containing_function
For each pair, decode from containing_function following fall-through and static branch targets
(bra, bt, bf, bt/s, bf/s; delay slots included), not following calls (bsr/jsr fall through),
stopping at rts/rte/rts/n/rtv/n/jmp/braf and at undecodable words. Reports whether 'entry' is an instruction
start on that flow, how it is reached (first predecessor), and how many instructions were decoded.
Read-only against the ROM. Used with emu/ghidra_scripts/LF79Reach.java (same algorithm on SLEIGH).
"""
import csv, os, struct, sys
import capstone

rom = open(os.environ.get('ROM', '2017_WRX_FA20DIT_6MTread_image.bin'), 'rb').read()
md = capstone.Cs(capstone.CS_ARCH_SH, capstone.CS_MODE_BIG_ENDIAN | capstone.CS_MODE_SH2A | capstone.CS_MODE_SHFPU)
w = lambda a: struct.unpack('>H', rom[a:a + 2])[0]


def dec(a):
    return next(md.disasm(rom[a:a + 4], a), None)


def succ(a):
    """Return (size, successors, delayed) for the instruction at a, or None."""
    i = dec(a)
    if i is None:
        return None
    x = w(a)
    n = a + i.size
    h = x >> 12
    if h == 0xA:                                   # bra
        d = x & 0xFFF; d -= 0x1000 if d & 0x800 else 0
        return i.size, [a + 4 + 2 * d], True
    if (x & 0xFF00) in (0x8900, 0x8B00):           # bt, bf
        d = x & 0xFF; d -= 0x100 if d & 0x80 else 0
        return i.size, [n, a + 4 + 2 * d], False
    if (x & 0xFF00) in (0x8D00, 0x8F00):           # bt/s, bf/s
        d = x & 0xFF; d -= 0x100 if d & 0x80 else 0
        return i.size, [a + 4, a + 4 + 2 * d], True
    lo = x & 0xF0FF
    if x in (0x000B, 0x002B) or lo in (0x402B, 0x0023):   # rts, rte, jmp, braf
        return i.size, [], True
    if x == 0x006B or lo == 0x007B:                 # rts/n, rtv/n Rm
        return i.size, [], False
    if h == 0xB or lo in (0x400B, 0x0003):         # bsr, jsr, bsrf: delay slot then fall through
        return i.size, [a + 4], True
    return i.size, [n], False


def reach(start, target, limit=20000):
    seen = {}
    work = [(start, None)]
    while work and len(seen) < limit:
        a, frm = work.pop()
        if a in seen or a >= len(rom) or (0x10000 <= a < 0x70000):
            continue
        r = succ(a)
        if r is None:
            continue
        seen[a] = frm
        size, nxt, delayed = r
        if delayed:                                # the slot executes too
            s = a + 2
            if s not in seen and succ(s) is not None:
                seen[s] = a
        for t in nxt:
            work.append((t, a))
    return target in seen, seen.get(target), len(seen)


def main():
    rows = list(csv.DictReader(open(sys.argv[1])))
    with open(sys.argv[2], 'w', newline='') as f:
        wr = csv.writer(f, lineterminator='\n')
        wr.writerow(['entry', 'containing_function', 'reached', 'from', 'decoded'])
        for r in rows:
            e, c = int(r['entry'], 16), int(r['containing_function'], 16)
            ok, frm, n = reach(c, e)
            wr.writerow([f"0x{e:x}", f"0x{c:x}", 'yes' if ok else 'no', f"0x{frm:x}" if frm is not None else '', n])


if __name__ == '__main__':
    main()
