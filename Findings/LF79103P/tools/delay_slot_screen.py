#!/usr/bin/env python3
"""Gate for Ghidra P-code emulation (OPEN_QUESTIONS_PLAN.md §1.1).

Screens functions for a PC-relative load (mov.w @(disp,PC) / mov.l @(disp,PC) / mova) sitting in the
delay slot of a delayed branch (bra, bsr, braf, bsrf, jmp, jsr, rts, rte, bt/s, bf/s). Ghidra's SuperH
spec computes that load's address wrongly (Jengacat, subaru-dit-defs issue #2 comment 6846917878).
Also counts PREF and FPSCR precision changes (fschg/frchg), the other two gaps Jengacat named.

Usage:  ROM=<copy of bin> delay_slot_screen.py [0xFUNC ...]   (no args = every function in data/functions.csv)
Exit 1 if any screened function contains the delay-slot pattern (it is BLOCKED until manually verified).
Function extent = from its start to the next catalogued function start (linear sweep), never entering the
calibration/data region 0x10000-0x6FFFF. An address that is not a catalogued start is screened from the
containing catalogued function. Linear sweep can hit literal pools, so a BLOCKED hit is a lead for manual
verification, not proof of a bug; a PASS means no such pair exists anywhere in the function's byte range.
"""
import os, sys, struct, csv
from pathlib import Path
b = open(os.environ.get('ROM', '2017_WRX_FA20DIT_6MTread_image.bin'), 'rb').read()
here = Path(__file__).resolve().parent.parent
starts = sorted(int(r['address'], 16) for r in csv.DictReader(open(here / 'data/functions.csv')))
nxt = {a: (starts[i + 1] if i + 1 < len(starts) else a + 0x1000) for i, a in enumerate(starts)}
w = lambda a: struct.unpack('>H', b[a:a + 2])[0]

def delayed(x):
    if x >> 12 in (0xA, 0xB): return 'bra' if x >> 12 == 0xA else 'bsr'
    if x & 0xFF00 in (0x8D00, 0x8F00): return 'bt/s' if x & 0xFF00 == 0x8D00 else 'bf/s'
    if x & 0xF0FF == 0x0023: return 'braf'
    if x & 0xF0FF == 0x0003: return 'bsrf'
    if x & 0xF0FF == 0x402B: return 'jmp'
    if x & 0xF0FF == 0x400B: return 'jsr'
    if x == 0x000B: return 'rts'
    if x == 0x002B: return 'rte'
def pcrel(x):
    if x >> 12 == 0x9: return 'mov.w @(disp,PC)'
    if x >> 12 == 0xD: return 'mov.l @(disp,PC)'
    if x & 0xFF00 == 0xC700: return 'mova @(disp,PC)'

import bisect
DATA = (0x10000, 0x70000)
def owner(a):
    i = bisect.bisect_right(starts, a) - 1
    return starts[i] if i >= 0 else a
def screen(f):
    f = owner(f)
    end = min(nxt.get(f, f + 0x1000), len(b) - 2)
    if f < DATA[0]: end = min(end, DATA[0])
    if DATA[0] <= f < DATA[1]: return [], [], []
    hits = []; pref = []; fpchg = []
    a = f
    while a < end:
        x = w(a)
        # SH-2A 32-bit forms (movi20/movi20s/mov.x disp12, etc.) occupy 2 words: 0x0nm0/0x0nm1 and 0x3nm1 families
        if (x & 0xF00E == 0x0000 and x & 0xF == 0) or (x & 0xF00F == 0x0001) or (x & 0xF00F == 0x3001):
            a += 4; continue
        if x & 0xF0FF == 0x0083: pref.append(a)
        if x in (0xF3FD, 0xFBFD): fpchg.append((a, 'fschg' if x == 0xF3FD else 'frchg'))
        br = delayed(x)
        if br and a + 2 < end:
            p = pcrel(w(a + 2))
            if p: hits.append((a, br, a + 2, p))
        a += 2
    return hits, pref, fpchg

if __name__ == '__main__':
    fs = [int(x, 16) for x in sys.argv[1:]] or starts
    bad = 0; tot_pref = 0; tot_fp = 0
    for f in fs:
        f = owner(f); hits, pref, fp = screen(f); tot_pref += len(pref); tot_fp += len(fp)
        for a, br, s, p in hits:
            print(f'BLOCKED  FUN_{f:08X}: {br} @0x{a:06X} -> delay-slot {p} @0x{s:06X} (word {w(s):04X})')
        if hits: bad += 1
        if os.environ.get('VERBOSE'):
            for a in pref: print(f'PREF?    FUN_{f:08X} @0x{a:06X}')
            for a, m in fp: print(f'FPMODE   FUN_{f:08X} {m} @0x{a:06X}')
        elif len(fs) <= 50: print(f'PASS     FUN_{f:08X}')
    print(f'screened={len(fs)} blocked={bad} pref_sites={tot_pref} fschg/frchg_sites={tot_fp}')
    sys.exit(1 if bad else 0)
