#!/usr/bin/env python3
"""Minimal SH-2A decoder for the S0 descriptor resolver (see S0_DESCRIPTOR_RESOLVER.md section 5.2).

Knows only the encodings S0 needs: instruction length, constant loads (MOVI20, MOVI20S, MOV #imm,
MOV.L/MOV.W @(disp,PC)), ADD #imm, MOV Rm,Rn, calls (JSR, JSR/N, BSR, BSRF) and control transfers
(branches, RTS, RTS/N, RTV/N, JMP, BRAF, RTE). Every other instruction is "opaque": it is assumed to
clobber the registers named in its Rn and Rm fields and R0 (conservative). No Capstone here: the
devbox Capstone 5.0.6 segfaults on some undefined SH-2A encodings, so a full-ROM Capstone sweep is
unsafe. Read-only against the ROM.
"""
import struct

U16 = struct.Struct('>H')
U32 = struct.Struct('>I')

def s8(v):
    return v - 0x100 if v & 0x80 else v

def s12(v):
    return v - 0x1000 if v & 0x800 else v

def s16(v):
    return v - 0x10000 if v & 0x8000 else v

def s20(v):
    return v - 0x100000 if v & 0x80000 else v


class Insn:
    """One decoded instruction. kind is one of:
    'const'  (dst=Rn, value)              MOVI20, MOVI20S, MOV #imm, MOV.L/W @(disp,PC)
    'add'    (dst=Rn, imm)                ADD #imm,Rn
    'mov'    (dst=Rn, src=Rm)             MOV Rm,Rn
    'call'   (reg=Rn or target, slot)     JSR @Rn, JSR/N @Rn (no slot), BSR disp, BSRF Rn
    'xfer'   (target or None, slot)       BRA/BT/BF/BT.S/BF.S/RTS/RTS/N/RTV/N/JMP/BRAF/RTE
    'clobber_all'                         MOVML.L/MOVMU.L @R15+, RESBANK
    'opaque' (clob=set of regs)
    Memory reads through a base register also carry mem=(base, disp, width, op, bit) with op one of
    'ld' (sign-extending), 'ldu' (zero-extending), 'fld' (FPU single), 'bit' (bit op on a byte; bit = 0-7);
    a trailing '+' marks post-increment (@Rm+: the base register advances by the width). Base 16 = GBR.
    GBR writes carry gbr=('set', Rm) for LDC Rm,GBR or ('lost', None) for LDC.L @Rm+,GBR.
    Loads into a general register also carry ld_dst (the destination); stores through a base register carry
    st=(base, disp, width, src_reg) (base 16 = GBR). word = the first 16-bit word (for opaque semantics).
    """
    __slots__ = ('addr', 'size', 'kind', 'dst', 'src', 'value', 'imm', 'reg', 'target', 'slot',
                 'clob', 'lit', 'text', 'mem', 'gbr', 'ld_dst', 'st', 'word')

    def __init__(self, addr, size, kind, **kw):
        self.addr, self.size, self.kind = addr, size, kind
        for k in self.__slots__[3:]:
            setattr(self, k, kw.get(k))

    def __repr__(self):
        return '<%06x %s %s>' % (self.addr, self.kind, self.text or '')


def length(b, a):
    """Instruction length at a (2 or 4) by the SH-2A 32-bit first-word patterns."""
    w = U16.unpack_from(b, a)[0]
    if (w & 0xF00E) == 0x0000:            # MOVI20 / MOVI20S
        return 4
    if (w & 0xF00F) in (0x3001, 0x3009):  # MOV/MOVU/FMOV @(disp12) ; bit ops @(disp12)
        return 4
    return 2


def decode(b, a):
    w = U16.unpack_from(b, a)[0]
    n, m = (w >> 8) & 0xF, (w >> 4) & 0xF
    hi = w >> 12
    if (w & 0xF00E) == 0x0000:
        imm = s20((((w >> 4) & 0xF) << 16) | U16.unpack_from(b, a + 2)[0])
        if w & 1:
            v, t = (imm << 8) & 0xFFFFFFFF, 'movi20s'
        else:
            v, t = imm & 0xFFFFFFFF, 'movi20'
        return Insn(a, 4, 'const', dst=n, value=v, text='%s #%#x,r%d' % (t, v, n))
    if (w & 0xF00F) in (0x3001, 0x3009):
        # 32-bit disp12 forms: MOV.x @(disp12,Rm),Rn writes Rn; stores and bit ops write no GPR.
        # Rn is clobbered for every sub-op (stores over-invalidate; that is only conservative).
        w2 = U16.unpack_from(b, a + 2)[0]
        sub, d12 = w2 >> 12, w2 & 0xFFF
        mem = None
        st = ld_dst = None
        if (w & 0xF) == 0x1:
            # MOV.B/W/L, MOVU.B/W, FMOV.S @(disp12,Rm),Rn ; MOV.B/W/L Rm,@(disp12,Rn)  (SH-2A 32-bit forms)
            form = {0x4: (1, 'ld'), 0x5: (2, 'ld'), 0x6: (4, 'ld'), 0x8: (1, 'ldu'), 0x9: (2, 'ldu'),
                    0x7: (4, 'fld')}.get(sub)
            if form:
                mem = (m, d12 * form[0], form[0], form[1], None)
                ld_dst = n if form[1] != 'fld' else None
            elif sub in (0x0, 0x1, 0x2):
                st = (n, d12 << sub, 1 << sub, m)
        elif not (w & 0x0080):
            # bit ops on @(disp12,Rn): 0011nnnn0iii1001 + oooo dddd dddd dddd
            mem = (n, d12, 1, 'bit', (w >> 4) & 7)
        return Insn(a, 4, 'opaque', clob={n} if ld_dst is not None else set(), text='disp12',
                    mem=mem, ld_dst=ld_dst, st=st, word=w)
    if hi == 0xE:
        return Insn(a, 2, 'const', dst=n, value=s8(w & 0xFF) & 0xFFFFFFFF, text='mov #%d,r%d' % (s8(w & 0xFF), n))
    if hi == 0xD:
        la = ((a + 4) & ~3) + (w & 0xFF) * 4
        return Insn(a, 2, 'const', dst=n, value=U32.unpack_from(b, la)[0], lit=la,
                    text='mov.l @(%#x),r%d' % (la, n))
    if hi == 0x9:
        la = a + 4 + (w & 0xFF) * 2
        return Insn(a, 2, 'const', dst=n, value=s16(U16.unpack_from(b, la)[0]) & 0xFFFFFFFF, lit=la,
                    text='mov.w @(%#x),r%d' % (la, n))
    if hi == 0x7:
        return Insn(a, 2, 'add', dst=n, imm=s8(w & 0xFF), text='add #%d,r%d' % (s8(w & 0xFF), n))
    if (w & 0xF00F) == 0x6003:
        return Insn(a, 2, 'mov', dst=n, src=m, text='mov r%d,r%d' % (m, n))
    if (w & 0xF0FF) == 0x400B:
        return Insn(a, 2, 'call', reg=n, slot=True, text='jsr @r%d' % n)
    if (w & 0xF0FF) == 0x404B:
        return Insn(a, 2, 'call', reg=n, slot=False, text='jsr/n @r%d' % n)
    if hi == 0xB:
        t = a + 4 + 2 * s12(w & 0xFFF)
        return Insn(a, 2, 'call', target=t, slot=True, text='bsr %#x' % t)
    if (w & 0xF0FF) == 0x0003:
        return Insn(a, 2, 'call', reg=None, slot=True, text='bsrf r%d' % n)
    if hi == 0xA:
        t = a + 4 + 2 * s12(w & 0xFFF)
        return Insn(a, 2, 'xfer', target=t, slot=True, text='bra %#x' % t)
    if (w & 0xFF00) in (0x8900, 0x8B00, 0x8D00, 0x8F00):  # BT, BF, BT/S, BF/S
        t = a + 4 + 2 * s8(w & 0xFF)
        return Insn(a, 2, 'xfer', target=t, slot=(w & 0x0400) != 0, text='bcc %#x' % t)
    if w in (0x000B, 0x002B):                            # RTS, RTE
        return Insn(a, 2, 'xfer', slot=True, text='rts')
    if w == 0x006B or (w & 0xF0FF) == 0x007B:            # RTS/N, RTV/N
        return Insn(a, 2, 'xfer', slot=False, text='rts/n')
    if (w & 0xF0FF) == 0x402B:                           # JMP @Rn: target = Rn
        return Insn(a, 2, 'xfer', slot=True, reg=n, text='jmp')
    if (w & 0xF0FF) == 0x0023:                           # BRAF Rn: target = PC + 4 + Rn
        return Insn(a, 2, 'xfer', slot=True, reg=n, text='braf')
    if (w & 0xF0FF) == 0x401E:                           # LDC Rm,GBR
        return Insn(a, 2, 'opaque', clob=set(), gbr=('set', n), text='ldc r%d,gbr' % n)
    if (w & 0xF0FF) == 0x4017:                           # LDC.L @Rm+,GBR
        return Insn(a, 2, 'opaque', clob={n}, gbr=('lost', None), text='ldc.l @r%d+,gbr' % n)
    if (w & 0xF0FF) in (0x40F4, 0x40F5) or w == 0x005B:  # MOVMU.L/MOVML.L @R15+,Rn ; RESBANK
        return Insn(a, 2, 'clobber_all', text='movm/resbank')
    mem = _mem16(w, n, m)
    ld_dst = None
    if mem is not None and mem[3] in ('ld', 'ld+'):
        ld_dst = 0 if (w >> 12) in (0x8, 0xC) else n
    return Insn(a, 2, 'opaque', clob=_clobbers(w, n, m), text='%04x' % w, mem=mem, ld_dst=ld_dst,
                st=_st16(w, n, m), word=w)


def _st16(w, n, m):
    """(base, disp, width, src) for the 16-bit stores through a base register, else None."""
    hi, lo = w >> 12, w & 0xF
    if hi == 0x2 and lo in (0x0, 0x1, 0x2):                        # MOV.x Rm,@Rn
        return (n, 0, 1 << lo, m)
    if hi == 0x1:                                                  # MOV.L Rm,@(disp,Rn)
        return (n, (w & 0xF) * 4, 4, m)
    if (w & 0xFF00) in (0x8000, 0x8100):                           # MOV.B/W R0,@(disp,Rn)
        width = 1 << ((w >> 8) & 1)
        return (m, (w & 0xF) * width, width, 0)
    if (w & 0xFF00) in (0xC000, 0xC100, 0xC200):                   # MOV.x R0,@(disp,GBR)
        width = 1 << ((w >> 8) & 3)
        return (16, (w & 0xFF) * width, width, 0)
    return None


def _mem16(w, n, m):
    """(base, disp, width, op, bit) for the 16-bit reads through a base register, else None."""
    hi, lo = w >> 12, w & 0xF
    if hi == 0x6 and lo in (0x0, 0x1, 0x2):                        # MOV.x @Rm,Rn
        return (m, 0, 1 << (lo & 3), 'ld', None)
    if hi == 0x6 and lo in (0x4, 0x5, 0x6):                        # MOV.x @Rm+,Rn (Rm += width; Rm == Rn: load wins)
        return (m, 0, 1 << (lo & 3), 'ld+', None)
    if hi == 0x5:                                                 # MOV.L @(disp,Rm),Rn
        return (m, (w & 0xF) * 4, 4, 'ld', None)
    if (w & 0xFF00) == 0x8400:                                    # MOV.B @(disp,Rm),R0
        return (m, w & 0xF, 1, 'ld', None)
    if (w & 0xFF00) == 0x8500:                                    # MOV.W @(disp,Rm),R0
        return (m, (w & 0xF) * 2, 2, 'ld', None)
    if (w & 0xFF00) in (0xC400, 0xC500, 0xC600):                   # MOV.x @(disp,GBR),R0
        width = 1 << ((w >> 8) & 3)
        return (16, (w & 0xFF) * width, width, 'ld', None)
    if hi == 0xF and lo == 0x8:                                    # FMOV.S @Rm,FRn
        return (m, 0, 4, 'fld', None)
    if hi == 0xF and lo == 0x9:                                    # FMOV.S @Rm+,FRn
        return (m, 0, 4, 'fld+', None)
    return None


def _clobbers(w, n, m):
    """GPRs an opaque 16-bit instruction may write. Exact where the format is simple, else
    over-approximated (Rn, Rm and R0)."""
    hi, lo = w >> 12, w & 0xF
    if hi == 0x1:                     # MOV.L Rm,@(disp,Rn)
        return set()
    if hi in (0x2, 0x3, 0x5):         # stores/logic on Rn ; arith Rm,Rn ; MOV.L @(disp,Rm),Rn
        return {n}
    if hi == 0x6:                     # MOV.x @Rm+,Rn also writes Rm
        return {n, m} if lo in (0x4, 0x5, 0x6) else {n}
    if hi == 0xC:                     # GBR / R0-implicit forms (loads, MOVA, logic #imm)
        return {0}
    if hi == 0xF:                             # FPU: writes FP registers only, except the address register of
        if lo == 0x9:                         #   FMOV.S @Rm+,FRn (Rm += 4)
            return {m}
        if lo == 0xB:                         #   FMOV.S FRm,@-Rn (Rn -= 4)
            return {n}
        if (w & 0xFF) in (0x8D, 0x9D, 0x2D, 0x3D, 0x5D, 0x0D, 0x1D, 0x6D, 0x7D, 0x4D, 0xED, 0xFD) or \
                lo in (0x0, 0x1, 0x2, 0x3, 0x4, 0x5, 0x6, 0x7, 0x8, 0xA, 0xC, 0xE):
            return set()
        return {n, m, 0}
    if hi == 0x8:
        sub = (w >> 8) & 0xF
        if sub in (0x0, 0x1, 0x8):            # MOV.B/W R0,@(disp,Rn) ; CMP/EQ #imm,R0
            return set()
        if sub in (0x4, 0x5):                 # MOV.B/W @(disp,Rm),R0
            return {0}
        if sub in (0x6, 0x7):                 # BCLR/BSET/BST/BLD #imm3,Rn (Rn in bits 4-7)
            return {m}
    if hi == 0x0 and lo in (0x2, 0xA) or (hi == 0x0 and (w & 0xFF) in (0x29, 0x39)):
        return {n}                            # STC/STS x,Rn ; MOVT / MOVRT Rn
    if hi == 0x4 and lo in (0xA, 0xE):        # LDS / LDC Rm,x: no general register written
        return set()
    if hi == 0x4 and lo in (0x6, 0x7):        # LDS.L / LDC.L @Rm+,x: Rm advances
        return {n}
    if hi == 0x4 and lo in (0x2, 0x3):        # STS.L / STC.L x,@-Rn: Rn decrements
        return {n}
    if hi == 0x0 and lo in (0xC, 0xD, 0xE):   # MOV.x @(R0,Rm),Rn writes Rn only


        return {n}
    if hi == 0x0 and lo in (0x4, 0x5, 0x6, 0x7):   # MOV.x Rm,@(R0,Rn) stores; MUL.L writes MACL
        return set()
    return {n, m, 0}


def sweep(b, lo, hi, entries=()):
    """Linear sweep of [lo, hi) with forced instruction boundaries at the given entry points.
    Returns a dict addr -> Insn. An instruction that would straddle an entry point is cut to a
    2-byte opaque word (the entry wins)."""
    ent = sorted(e for e in set(entries) if lo <= e < hi)
    out = {}
    a, k = lo, 0
    while a < hi:
        while k < len(ent) and ent[k] <= a:
            k += 1
        nxt = ent[k] if k < len(ent) else hi
        size = length(b, a)
        if a + size > nxt:
            out[a] = Insn(a, 2, 'opaque', clob=set(range(16)), text='cut')
            a += 2
            continue
        ins = decode(b, a)
        out[a] = ins
        a += ins.size
    return out


def explore(b, entries, ranges):
    """Recursive-descent decode from the entry points: follow fall-through, branch targets and BSR targets;
    stop after an unconditional transfer (and its delay slot). Literal pools are never decoded as code.
    ranges: [(lo, hi)] that code may occupy. Returns a dict addr -> Insn. An address that would start inside an
    already decoded instruction is skipped (first decode wins)."""
    def ok(a):
        return a % 2 == 0 and any(lo <= a < hi for lo, hi in ranges)
    out, cover = {}, set()
    work = [e for e in sorted(set(entries)) if ok(e)]
    while work:
        a = work.pop()
        while ok(a) and a not in out and a not in cover:
            ins = decode(b, a)
            out[a] = ins
            if ins.size == 4:
                cover.add(a + 2)
            nxt = a + ins.size
            if ins.target is not None and ok(ins.target) and ins.target not in out:
                work.append(ins.target)
            if ins.kind == 'xfer' and not ins.text.startswith('bcc'):
                if ins.slot and ok(nxt) and nxt not in out and nxt not in cover:
                    slot = decode(b, nxt)
                    out[nxt] = slot
                    if slot.size == 4:
                        cover.add(nxt + 2)
                break
            a = nxt
    return out
