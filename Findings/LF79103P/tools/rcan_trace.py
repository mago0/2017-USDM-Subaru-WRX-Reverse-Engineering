#!/usr/bin/env python3
"""Linear-sweep constant propagation to find RCAN-TL1 register accesses in the LF79103P ROM.

For every catalogued function (data/functions.csv) it walks the code linearly (Capstone gives the
instruction boundaries; the SH-2A encodings below are decoded from the raw words), tracks registers
that hold compile-time constants (movi20/movi20s, mov.l/mov.w @(disp,PC), mov #imm, add #imm,
mov/add Rm,Rn), and records every load/store/bit-op whose effective address falls in an SH7254R
RCAN-TL1 window. Caller-saved r0-r7 are forgotten at bsr/jsr/braf/bsrf; there is no CFG, so
constants flowing across join points are NOT merged: results are 'Medium' confidence and every row
carries the instruction address so it can be checked by hand.

Read-only against the ROM. Usage:
  ROM=<bin> python3 tools/rcan_trace.py [--csv data/rcan_accesses.csv]
"""
import os, struct, csv, sys, collections
import capstone
sys.path.insert(0, os.path.dirname(__file__))
from rcan_scan import label

ROM = os.environ.get('ROM', '2017_WRX_FA20DIT_6MTread_image.bin')
b = open(ROM, 'rb').read()
md = capstone.Cs(capstone.CS_ARCH_SH, capstone.CS_MODE_SH2A | capstone.CS_MODE_BIG_ENDIAN)
M32 = 0xFFFFFFFF
SZ = {0: 'b', 1: 'w', 2: 'l'}
BITOPS = {0: 'bclr', 1: 'bset', 2: 'bst', 3: 'bld', 4: 'band', 5: 'bor', 6: 'bxor'}

def s8(x): return x - 256 if x > 127 else x

def in_window(a):
    return label(a & M32) is not None

def trace(fstart, fend, out):
    c = {}
    a = fstart
    while a < fend:
        w = struct.unpack('>H', b[a:a + 2])[0]
        ins = next(md.disasm(b[a:a + 4], a), None)
        size = ins.size if ins else 2
        w2 = struct.unpack('>H', b[a + 2:a + 4])[0] if size == 4 else 0
        n, m = (w >> 8) & 15, (w >> 4) & 15
        hi = w >> 12

        def acc(addr, kind, sz):
            addr &= M32
            if (sz == 'w' and addr & 1) or (sz == 'l' and addr & 3):
                return                            # misaligned access cannot be real: data decoded as code
            if in_window(addr):
                out.append((a, addr, kind, sz))

        # ---- constant loads
        if size == 4 and (w & 0xf00e) == 0 and (w & 0xf) < 2:
            imm = (m << 16) | w2
            if imm & 0x80000: imm -= 1 << 20
            c[n] = ((imm << 8) if (w & 1) else imm) & M32
        elif hi == 0xD:
            la = ((a + 4) & ~3) + (w & 0xFF) * 4
            c[n] = struct.unpack('>I', b[la:la + 4])[0] if la + 4 <= len(b) else None
        elif hi == 0x9:
            la = a + 4 + (w & 0xFF) * 2
            v = struct.unpack('>H', b[la:la + 2])[0] if la + 2 <= len(b) else None
            c[n] = (v - 0x10000 if v and v & 0x8000 else v) if v is not None else None
            if c[n] is not None: c[n] &= M32
        elif hi == 0xE:
            c[n] = s8(w & 0xFF) & M32
        elif hi == 0x7:
            if c.get(n) is not None: c[n] = (c[n] + s8(w & 0xFF)) & M32
        elif hi == 0x6 and (w & 0xF) == 3:
            c[n] = c.get(m)
        elif hi == 0x3 and (w & 0xF) == 0xC:
            c[n] = (c[n] + c[m]) & M32 if c.get(n) is not None and c.get(m) is not None else None
        # ---- memory accesses with a known base
        elif hi == 0x6 and (w & 3) in (0, 1, 2) and (w & 0xC) == 0 and c.get(m) is not None:
            acc(c[m], 'R', SZ[w & 3]); c[n] = None
        elif hi == 0x6 and (w & 3) in (0, 1, 2) and (w & 0xC) == 4 and c.get(m) is not None:
            acc(c[m], 'R', SZ[w & 3]); c[n] = None   # @Rm+ (post-increment, base not advanced in model)
        elif hi == 0x2 and (w & 3) in (0, 1, 2) and (w & 0xC) == 0 and c.get(n) is not None:
            acc(c[n], 'W', SZ[w & 3])
        elif hi == 0x2 and (w & 3) in (0, 1, 2) and (w & 0xC) == 4 and c.get(n) is not None:
            acc(c[n], 'W', SZ[w & 3])
        elif hi == 0x0 and (w & 0xC) == 0xC and (w & 3) in (0, 1, 2) and c.get(m) is not None and c.get(0) is not None:
            acc(c[m] + c[0], 'R', SZ[w & 3]); c[n] = None      # mov.x @(R0,Rm),Rn
        elif hi == 0x0 and (w & 0xC) == 0x4 and (w & 3) in (0, 1, 2) and c.get(n) is not None and c.get(0) is not None:
            acc(c[n] + c[0], 'W', SZ[w & 3])                   # mov.x Rm,@(R0,Rn)
        elif (w >> 8) == 0x84 and c.get((w >> 4) & 15) is not None:
            acc(c[(w >> 4) & 15] + (w & 15), 'R', 'b'); c[0] = None
        elif (w >> 8) == 0x85 and c.get((w >> 4) & 15) is not None:
            acc(c[(w >> 4) & 15] + (w & 15) * 2, 'R', 'w'); c[0] = None
        elif (w >> 8) == 0x80 and c.get((w >> 4) & 15) is not None:
            acc(c[(w >> 4) & 15] + (w & 15), 'W', 'b')
        elif (w >> 8) == 0x81 and c.get((w >> 4) & 15) is not None:
            acc(c[(w >> 4) & 15] + (w & 15) * 2, 'W', 'w')
        elif hi == 0x5 and c.get(m) is not None:
            acc(c[m] + (w & 15) * 4, 'R', 'l'); c[n] = None
        elif hi == 0x1 and c.get(n) is not None:
            acc(c[n] + (w & 15) * 4, 'W', 'l')
        elif size == 4 and hi == 0x3 and (w & 0xF) == 1:        # 32-bit mov.x with disp12
            op = w2 >> 12; d = w2 & 0xFFF
            if op in (0, 1, 2) and c.get(n) is not None:       # store Rm,@(disp12,Rn)
                acc(c[n] + d * (1 << op), 'W', SZ[op])
            elif op in (4, 5, 6) and c.get(m) is not None:     # load @(disp12,Rm),Rn
                acc(c[m] + d * (1 << (op - 4)), 'R', SZ[op - 4]); c[n] = None
        elif size == 4 and hi == 0x3 and (w & 0xF) == 9 and not (w & 0x80):
            bop = w2 >> 12
            if c.get(n) is not None and bop in BITOPS:
                acc(c[n] + (w2 & 0xFFF), BITOPS[bop] + '#%d' % ((w >> 4) & 7), 'b')
        else:
            # any other write to a register invalidates it conservatively when it is the destination of a
            # simple 'n'-field instruction we do not model
            if hi in (0x4, 0x6, 0x7, 0x3, 0x2, 0x0, 0x1, 0x5) and size == 2 and hi in (0x6, 0x4):
                c[n] = None
        if ins and ins.mnemonic in ('bsr', 'jsr', 'jsr/n', 'bsrf'):
            for r in range(8): c[r] = None
        a += size

def run():
    fs = sorted(int(r[0], 16) for r in list(csv.reader(open(os.path.join(os.path.dirname(__file__), '..', 'data', 'functions.csv'))))[1:])
    fs.append(0x200000)
    rows = []
    for i in range(len(fs) - 1):
        out = []
        if 0x10000 <= fs[i] < 0x67000:          # calibration data: linear sweep would decode tables as code
            continue
        trace(fs[i], min(fs[i + 1], fs[i] + 0x1000), out)   # cap span: catalogue gaps can be huge
        for a, addr, kind, sz in out:
            ch, reg = label(addr)
            if reg.startswith('reserved') or reg.startswith('off_') or '(gap)' in reg:
                continue                          # not a documented register: treat as a false positive
            rows.append((fs[i], a, addr, ch, reg, kind, sz))
    return rows

if __name__ == '__main__':
    rows = run()
    if '--csv' in sys.argv:
        o = sys.argv[sys.argv.index('--csv') + 1]
        with open(o, 'w', newline='') as f:
            w = csv.writer(f)
            w.writerow(['function', 'insn_addr', 'effective_addr', 'channel', 'register', 'access', 'size', 'region'])
            for r in rows:
                reg = 'mixed(0xC0000-0x1BFFFF)' if 0xC0000 <= r[1] < 0x1C0000 else ('bandB(0x1C0000+)' if r[1] >= 0x1C0000 else 'bandA')
                w.writerow(['%06x' % r[0], '%06x' % r[1], '%08X' % r[2], r[3], r[4], r[5], r[6], reg])
    cnt = collections.Counter((r[3], r[4]) for r in rows)
    for k, v in sorted(cnt.items()): print(k, v)
    print('accesses', len(rows), 'functions', len({r[0] for r in rows}))
