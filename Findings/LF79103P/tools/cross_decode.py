#!/usr/bin/env python3
"""Compare Ghidra's SLEIGH decode (emu/ghidra_scripts/LF79Listing.java output) with Capstone.

Usage: ROM=<bin> cross_decode.py <ghidra.tsv> <start-end> [<start-end> ...]   (hex, end exclusive)
Both tools decode the same byte ranges linearly. Per instruction it compares: start address and
length (instruction boundaries), mnemonic, the set of general/FP registers named, and for
PC-relative loads the literal address. Prints each mismatch and a summary; exit 1 on any mismatch.
Read-only against the ROM.

Known difference, reported as KNOWN-SZ and not counted as a mismatch: the SH-2A 32-bit
FMOV @(disp12,Rn) forms mean fmov.s (disp x4) when FPSCR.SZ = 0 and fmov.d (disp x8) when SZ = 1.
Capstone ignores SZ and always decodes fmov.d; Ghidra decodes fmov.s. The firmware runs with SZ = 0:
main clears SZ and PR at 0xCA8-0xCB0 (mask 0xFFE7FFFF at 0xCFC), checked in the emulator.
"""
import os, re, sys, struct
import capstone

rom = open(os.environ.get('ROM', '2017_WRX_FA20DIT_6MTread_image.bin'), 'rb').read()
md = capstone.Cs(capstone.CS_ARCH_SH, capstone.CS_MODE_BIG_ENDIAN | capstone.CS_MODE_SH2A | capstone.CS_MODE_SHFPU)
REG = re.compile(r'\b(r1[0-5]|r[0-9]|fr1[0-5]|fr[0-9]|dr[02468]|dr1[024]|pr|gbr|vbr|tbr|mach|macl|fpul|fpscr|sr)\b')

def norm_mn(m):
    m = m.lower()
    # fmov.s is Ghidra's name for the single-precision fmov forms (same encodings when FPSCR.SZ = 0)
    return {'bt.s': 'bt/s', 'bf.s': 'bf/s', 'fmov.s': 'fmov'}.get(m, m)

def literal(addr, word):
    op = word >> 12
    if op == 0x9: return addr + 4 + 2 * (word & 0xFF)
    if op == 0xD: return ((addr + 4) & ~3) + 4 * (word & 0xFF)
    if word & 0xFF00 == 0xC700: return ((addr + 4) & ~3) + 4 * (word & 0xFF)
    return None

def capstone_rows(s, e):
    rows = {}
    a = s
    while a < e:
        ins = next(md.disasm(rom[a:a + 4], a), None)
        if ins is None:
            rows[a] = (2, '.word', ''); a += 2; continue
        rows[a] = (ins.size, norm_mn(ins.mnemonic), ins.op_str.lower()); a += ins.size
    return rows

def main():
    g = {}
    for line in open(sys.argv[1]):
        a, n, mn, txt = line.rstrip('\n').split('\t')
        g[int(a, 16)] = (int(n), norm_mn(mn), txt)
    total = bad = known = 0
    for r in sys.argv[2:]:
        s, e = (int(x, 16) for x in r.split('-'))
        c = capstone_rows(s, e)
        for a in sorted(set(k for k in g if s <= k < e) | set(c)):
            total += 1
            gi, ci = g.get(a), c.get(a)
            why = []
            if gi is None or ci is None:
                why.append('boundary')
            else:
                if gi[0] != ci[0]: why.append(f'length {gi[0]}/{ci[0]}')
                if gi[1] != ci[1]: why.append(f'mnemonic {gi[1]}/{ci[1]}')
                gt = gi[2].split(' ', 1)[1] if ' ' in gi[2] else ''
                if set(REG.findall(gt)) != set(REG.findall(ci[2])): why.append('registers')
                w = struct.unpack('>H', rom[a:a + 2])[0]
                lit = literal(a, w) if gi[0] == 2 else None
                if lit is not None and gi[1] != '.word':
                    if f'0x{lit:x}' not in gi[2] or f'0x{lit:x}' not in ci[2]: why.append(f'literal 0x{lit:x}')
            if why and gi and ci and gi[0] == ci[0] == 4 and gi[1] == 'fmov' and ci[1] == 'fmov.d':
                known += 1
                print(f'{a:06x}  KNOWN-SZ ghidra={gi[2]!r} capstone={ci[1]} {ci[2]}')
                continue
            if why:
                bad += 1
                print(f'{a:06x}  ghidra={gi}  capstone={ci}  [{"; ".join(why)}]')
    print(f'compared={total} mismatches={bad} known_sz={known}')
    sys.exit(1 if bad else 0)

if __name__ == '__main__':
    main()
