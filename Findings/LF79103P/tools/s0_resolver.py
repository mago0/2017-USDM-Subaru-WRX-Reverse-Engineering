#!/usr/bin/env python3
"""S0 descriptor resolver (design: ../S0_DESCRIPTOR_RESOLVER.md).

Chain: data address -> descriptor -> loading site (the call that passes the descriptor in r4)
-> lookup routine (reviewed signature) -> verdict VERIFIED / MISMATCH / UNRESOLVED per table of
LF79103P_table_map.csv. Indirect references are never guessed: they stay UNRESOLVED.

Usage (from the repo root, inside devbox or any Python 3.10+):
  python3 Findings/LF79103P/tools/s0_resolver.py report [--out DIR]   write data/s0_*.csv
  python3 Findings/LF79103P/tools/s0_resolver.py resolve 0x102CC      one table, human-readable
Environment: ROM (image path, default 2017_WRX_FA20DIT_6MTread_image.bin).
Read-only: the image is opened read-only and never written.
"""
import ast, bisect, csv, hashlib, os, struct, sys
from dataclasses import dataclass, field

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import s0_decode as dec            # noqa: E402
from s0_routines import NOT_LOOKUP, load_routines  # noqa: E402

VERSION = 's0-m10'
# References: own decoder (s0_decode.py). Routine signatures: 'hand' (human review of a Capstone window) or
# 'auto' (s0_propose.py, Capstone dataflow). Ghidra cross-decode of sites and routines is milestone M5.
DECODERS = {'hand': 'own+capstone-hand', 'auto': 'own+capstone-auto', 'own': 'own'}
FINDINGS = os.path.dirname(HERE)
TABLE_MAP = os.path.join(FINDINGS, 'LF79103P_table_map.csv')
FUNCTIONS = os.path.join(FINDINGS, 'data', 'functions.csv')
ROUTINES_CSV = os.path.join(FINDINGS, 'data', 's0_routines.csv')
HARNESS_CSV = os.path.join(FINDINGS, 'data', 'indirect_descriptor_refs.csv')   # written by the harness thread
XCHECK_CSV = os.path.join(FINDINGS, 'data', 's0_crosscheck.csv')                # s0_crosscheck.py (M5)
XCHECK_ROUTINES = os.path.join(FINDINGS, 'data', 's0_crosscheck_routines.csv')


def load_crosscheck():
    """(instructions own == Ghidra, routines Ghidra == Capstone) from the M5 cross-check, or empty sets."""
    agree, routines = set(), set()
    if os.path.exists(XCHECK_CSV):
        with open(XCHECK_CSV, newline='') as f:
            agree = {int(r['addr'], 16) for r in csv.DictReader(f) if r['agree'] == '1'}
    if os.path.exists(XCHECK_ROUTINES):
        with open(XCHECK_ROUTINES, newline='') as f:
            routines = {int(r['routine'], 16) for r in csv.DictReader(f)
                        if r['ghidra_vs_capstone_mismatches'] == '0' and int(r['instructions']) > 0}
    return agree, routines
ROUTINES = load_routines(ROUTINES_CSV)
STOCK_SHA256 = '815a18b51a38e90e8af8c1dabbf6cfeeb3e989ffe5c566f4bb68e7b95b9d9dab'
CAL = (0x10000, 0x66000)            # calibration data (memory_map.md, "Calibration block")
DESC_SCANS = ((0x60000, 0x74000), (0x1F8000, 0x1FFFF0))   # descriptor candidate windows
AXIS_ROM = (0x6000, CAL[1])         # axes may also sit in the constant area below CAL (shared axes, e.g. 0x6284)
CODE_HI = 0x1F0000                  # live vector table starts here
DEPTH = 24                          # predecessor depth for the block dataflow (entry_state)
WIDTH = {'int8': 1, 'uint8': 1, 'int16': 2, 'uint16': 2, 'int32': 4, 'uint32': 4, 'any8': 1, 'any16': 2, 'any32': 4}
SIGNED = {'int8', 'int16', 'int32'}


# ---------------------------------------------------------------- data model

@dataclass
class CallRef:
    call: int                 # address of the JSR/JSR/N/BSR
    routine: int | None       # resolved call target
    r4: int | None            # value of r4 at the call (after the delay slot)
    r4_site: int | None       # instruction that produced r4 (first constant load of the chain)
    how: str                  # movi20 | movi20s | literal | mov-imm, with +add / +relay suffixes
    abi: bool = False         # r4 or the target survived an earlier call (callee-saved ABI assumed)
    in_slot: bool = False     # r4 was set in the delay slot
    provenance: str = 'direct'  # 'direct' (own decoder) or 'harness:<method>' (indirect_descriptor_refs.csv)
    target_site: int | None = None  # instruction that produced the call target register (JSR @Rn)
    via_stack: bool = False   # target or r4 recovered through the stack-aware dataflow (s0_endpoints.Sym)
    via_ram: bool = False     # r4 is a RAM descriptor inside the start-up copy (read from its ROM source)


@dataclass
class Descriptor:
    addr: int
    kind: str                 # '2D' | '3D'
    nx: int                   # 2D: n
    ny: int                   # 2D: 1
    x_axis: int               # 2D: the axis
    y_axis: int | None        # 2D: None
    data: int
    pad_ok: bool              # low 3 bytes of each count word are 0
    layout: str = 'A2'        # A2 [n][axis][data], A3 [ny][Y][nx][X][data], B2 [data][axis][n],
                              # B3 [data][Y][X][ny,nx bytes] (16 bytes)

    @property
    def size(self):
        return {'A3': 20, 'B3': 16}.get(self.layout, 12)


LAYOUTS = ('A3', 'A2', 'B2', 'B3')


def sig_layout(sig):
    """Descriptor layout read by a routine signature (kind 2D/3D, layout 'A' or 'B')."""
    return {('3D', 'A'): 'A3', ('2D', 'A'): 'A2', ('2D', 'B'): 'B2', ('3D', 'B'): 'B3'}.get(
        (sig['kind'], sig.get('layout') or 'A'))


@dataclass
class Verdict:
    name: str
    storageaddress: int
    type: str
    storagetype: str
    verdict: str = 'UNRESOLVED'
    reasons: list = field(default_factory=list)
    descriptors: list = field(default_factory=list)
    calls: list = field(default_factory=list)
    routines: list = field(default_factory=list)
    cell_type_rom: str = ''
    data_extent: tuple | None = None
    notes: list = field(default_factory=list)
    review: str = ''
    ghidra: bool = False
    read_addrs: list = field(default_factory=list)   # 1D / switch / DTC-pair bytes whose reads are the evidence


# ---------------------------------------------------------------- ROM access

class Rom:
    def __init__(self, data, sha256=None):
        self.b = bytes(data)
        self.sha256 = sha256 or hashlib.sha256(self.b).hexdigest()

    @classmethod
    def load(cls, path=None):
        path = path or os.environ.get('ROM', '2017_WRX_FA20DIT_6MTread_image.bin')
        with open(path, 'rb') as f:
            return cls(f.read())

    def u8(self, a): return self.b[a]
    def u16(self, a): return struct.unpack_from('>H', self.b, a)[0]
    def s16(self, a): return struct.unpack_from('>h', self.b, a)[0]
    def u32(self, a): return struct.unpack_from('>I', self.b, a)[0]

    def cell(self, a, t):
        fmt = {'int8': '>b', 'uint8': '>B', 'int16': '>h', 'uint16': '>H', 'int32': '>i', 'uint32': '>I'}[t]
        return struct.unpack_from(fmt, self.b, a)[0]


def read_descriptor(rom, a, layout):
    if layout in ('3D', '2D'):          # kind given: layout A
        layout = 'A3' if layout == '3D' else 'A2'
    if a < 0 or a + {'A3': 20, 'B3': 16}.get(layout, 12) > len(rom.b):
        return None
    if layout == 'B3':
        h = rom.u32(a + 12)
        return Descriptor(a, '3D', (h >> 16) & 0xFF, h >> 24, rom.u32(a + 8), rom.u32(a + 4), rom.u32(a),
                          (h & 0xFFFF) == 0, 'B3')
    if layout == 'A3':
        h0, h2 = rom.u32(a), rom.u32(a + 8)
        return Descriptor(a, '3D', h2 >> 24, h0 >> 24, rom.u32(a + 12), rom.u32(a + 4), rom.u32(a + 16),
                          (h0 & 0xFFFFFF) == 0 and (h2 & 0xFFFFFF) == 0, 'A3')
    if layout == 'B2':
        h2 = rom.u32(a + 8)
        return Descriptor(a, '2D', h2 >> 24, 1, rom.u32(a + 4), None, rom.u32(a), (h2 & 0xFFFFFF) == 0, 'B2')
    h0 = rom.u32(a)
    return Descriptor(a, '2D', h0 >> 24, 1, rom.u32(a + 4), None, rom.u32(a + 8), (h0 & 0xFFFFFF) == 0, 'A2')


def in_cal(a, n=1):
    return CAL[0] <= a and a + n <= CAL[1]


def structural_candidates(rom):
    """Section 5.1: word-aligned 2D/3D descriptor candidates in DESC_SCANS. Hints only."""
    out = []
    for a in (x for lo, hi in DESC_SCANS for x in range(lo, hi, 4)):
        for layout in LAYOUTS:
            d = read_descriptor(rom, a, layout)
            if plausible(d):
                out.append(d)
    return out


def plausible(d):
    """Section 5.1 structural test (alignment is checked per signature, ALIGN)."""
    if d is None or not d.pad_ok or not (2 <= d.nx <= 64) or not in_cal(d.data):
        return False
    if d.kind == '3D' and not (2 <= d.ny <= 64):
        return False
    axes = [d.x_axis] + ([d.y_axis] if d.kind == '3D' else [])
    return all(AXIS_ROM[0] <= ax < AXIS_ROM[1] for ax in axes)


RAM_COPY_LOOP = (0x8A4C8, bytes.fromhex('6056' '46ab' '6242' '3622' '8bfa'))  # FUN_0008A4BC copy loop
RAM_COPY_PTRS = (0x8A5BC, 0x8A5B8, 0x8A5C0)   # literals -> pointers to (source, destination, destination end)


def ram_copy(rom):
    """(ram_lo, ram_hi, rom_src) of the start-up copy ROM -> RAM done by FUN_0008A4BC, derived from the ROM:
    the loop bytes must match (mov.l @r5+,r0; mov.l r0,@r6+; mov.l @r4,r2; cmp/hs r2,r6; bf loop) and the three
    literal pointer chains give source, destination and end (longword copy while dst < end). None otherwise."""
    a, pat = RAM_COPY_LOOP
    if rom.b[a:a + len(pat)] != pat:
        return None
    src, dst, end = (rom.u32(rom.u32(p)) for p in RAM_COPY_PTRS)
    if not (0xFFF80000 <= dst < end <= 0xFFFA0000) or src + (end - dst) > len(rom.b):
        return None
    hi = dst + ((end - dst + 3) & ~3)
    return dst, hi, src


# ---------------------------------------------------------------- code analysis

def function_entries():
    with open(FUNCTIONS) as f:
        return [int(r['address'], 16) for r in csv.DictReader(f)]


def code_ranges(entries):
    lo = min(e for e in entries if e >= 0x100)
    hi_start = min(e for e in entries if e >= CAL[1])
    return [(lo & ~1, CAL[0]), (hi_start, CODE_HI)]


class Code:
    """Linear sweep (own decoder) with forced boundaries at known function entries."""

    def __init__(self, rom, exclude=()):
        """exclude: listed functions.csv entries not to use as decode seeds or function starts (false entries:
        labels inside a function or data islands; see s0_false_entries.py)."""
        self.rom = rom
        self.excluded = set(exclude)
        entries = [e for e in function_entries() if e not in self.excluded]
        ranges = code_ranges(entries)
        seeds = set(entries)
        for _ in range(3):      # recursive descent; each round adds the constant call targets it resolved
            self.insns = dec.explore(rom.b, seeds, ranges)
            self.order = sorted(self.insns)
            self.targets = set(entries) | {i.target for i in self.insns.values() if i.target is not None}
            self._calls = None
            self.__dict__.pop('_pred', None)
            self.__dict__.pop('_es', None)
            new = ({c.routine for c in self.calls() if c.routine is not None} | self.jump_targets()) - seeds
            new = {a for a in new if any(lo <= a < hi for lo, hi in ranges)}
            if not new:
                break
            seeds |= new
            entries = sorted(set(entries) | new)
        self._entries_extra = set(entries)
        self.order = sorted(self.insns)
        self._calls = None

    def block_start(self, i):
        """Index of the first instruction of the straight-line block that contains order[i].
        A block starts after a control transfer (and its delay slot) or at a branch target."""
        j = i
        while j > 0:
            if self.order[j] in self.targets:
                return j
            p = self.insns[self.order[j - 1]]
            if self.order[j - 1] + p.size != self.order[j]:
                return j                                      # a gap (literal pool) precedes: block start
            if p.kind == 'xfer':
                return j + 1 if p.slot and j == i else j
            if j >= 2:
                pp = self.insns[self.order[j - 2]]
                if pp.kind == 'xfer' and pp.slot:
                    return j
            j -= 1
        return 0

    def _preds(self):
        if not hasattr(self, '_pred'):
            self._pred = {}
            for k, a in enumerate(self.order):
                ins = self.insns[a]
                if ins.kind == 'xfer' and ins.target is not None:
                    self._pred.setdefault(ins.target, []).append(k)
            self._entries = set(getattr(self, '_entries_extra', None) or
                                (set(function_entries()) - getattr(self, 'excluded', set())))
            self._entries_sorted = sorted(self._entries)
        return self._pred

    def _simulate(self, start, end, regs):
        """Run the block instructions order[start:end] over regs (in place)."""
        k = start
        while k < end:
            ins = self.insns[self.order[k]]
            if ins.kind == 'call':
                if ins.slot and k + 1 < end:
                    _apply(regs, self.insns[self.order[k + 1]], False)
                    k += 1
                for r in range(8):          # caller-saved r0-r7 (SH C ABI)
                    regs.pop(r, None)
                for r, v in list(regs.items()):
                    regs[r] = v[:3] + (True, v[4])
            else:
                _apply(regs, ins, False)
            k += 1
        return regs

    def _exit_state(self, bi, depth):
        """Register state on the taken edge of the branch at index bi (its delay slot included)."""
        s = self.block_start(bi)
        regs = self._simulate(s, bi, self.entry_state(s, depth - 1))
        b = self.insns[self.order[bi]]
        if b.slot and bi + 1 < len(self.order):
            _apply(regs, self.insns[self.order[bi + 1]], False)
        return regs

    def entry_state(self, j, depth=DEPTH):
        """Constant registers known on entry to the block at index j: the values on which every
        predecessor edge agrees. Unknown predecessors (function entries, computed jumps, the
        depth limit) give an empty state. Memoised per (block, depth); returns a fresh dict."""
        if depth <= 0 or j <= 0:
            return {}
        key = (j, depth)
        cache = self.__dict__.setdefault('_es', {})
        if key not in cache:
            cache[key] = self._entry_state(j, depth)
        return dict(cache[key])

    def _entry_state(self, j, depth):
        pred = self._preds()
        a = self.order[j]
        if a in self._entries:
            return {}
        sources = []
        for bi in pred.get(a, []):
            sources.append(self._exit_state(bi, depth))
        p = self.insns[self.order[j - 1]]
        pp = self.insns[self.order[j - 2]] if j >= 2 else None
        if pp is not None and pp.kind == 'xfer' and pp.slot:
            if pp.text.startswith('bcc'):                     # BT/S, BF/S fall-through
                sources.append(self._exit_state(j - 2, depth))
        elif p.kind == 'xfer':
            if p.text.startswith('bcc'):                      # BT, BF fall-through
                s = self.block_start(j - 1)
                sources.append(self._simulate(s, j - 1, self.entry_state(s, depth - 1)))
        elif self.order[j - 1] + p.size == self.order[j]:     # plain fall-through into a target
            s = self.block_start(j - 1)
            sources.append(self._simulate(s, j, self.entry_state(s, depth - 1)))
        if not sources:
            return {}
        out = dict(sources[0])
        for src in sources[1:]:
            for r in list(out):
                o = src.get(r)
                if o is None or o[0] != out[r][0]:
                    del out[r]
                else:
                    out[r] = out[r][:3] + (out[r][3] or o[3], out[r][4])
        return out

    def jump_targets(self):
        """Constant targets of JMP @Rn / BRAF Rn (tail jumps, thunks), from the same block dataflow as call
        targets. Decoding continues there in the next round; the jump itself still ends its path."""
        out = set()
        self.__dict__.pop('_pred', None)
        for i, a in enumerate(self.order):
            x = self.insns[a]
            if x.kind != 'xfer' or x.text not in ('jmp', 'braf') or x.reg is None:
                continue
            s = self.block_start(i)
            regs = self._simulate(s, i, self.entry_state(s))
            v = regs.get(x.reg)
            if v is None:
                continue
            out.add(v[0] if x.text == 'jmp' else (a + 4 + v[0]) & 0xFFFFFFFF)
        return out

    def calls(self):
        if self._calls is None:
            self._calls = [self.analyze_call(i) for i, a in enumerate(self.order)
                           if self.insns[a].kind == 'call']
        return self._calls

    def analyze_call(self, i):
        call = self.insns[self.order[i]]
        s = self.block_start(i)
        regs = self._simulate(s, i, self.entry_state(s))
        # the target register is read before the delay slot executes
        if call.reg is not None:
            t = regs.get(call.reg)
            routine = t[0] if t else None
            t_abi = bool(t and t[3])
            t_site = t[1] if t else None
        else:
            routine, t_abi, t_site = call.target, False, None
        if call.slot and i + 1 < len(self.order):
            _apply(regs, self.insns[self.order[i + 1]], True)
        r4 = regs.get(4)
        if r4 is None:
            return CallRef(call.addr, routine, None, None, 'unknown', t_abi, target_site=t_site)
        return CallRef(call.addr, routine, r4[0], r4[1], r4[2], r4[3] or t_abi, r4[4], target_site=t_site)

    def accesses(self, lo=CAL[0], hi=CAL[1], budget=512):
        """Memory reads through a register that holds a constant in [lo, hi). From each constant load, a bounded
        depth-first walk over real control-flow paths: fall-through, both successors of conditional branches and
        the target of BRA (delay slots executed); copies, ADD #imm and @Rm+ tracked; r0-r7 dropped at calls; a path
        ends at RTS/JMP/BRAF or when `budget` instructions have been visited from that load. Indexed reads
        @(R0,Rm) use R0 when it holds a constant on the path. Returns eff_addr -> [(site, width, op, bit, load)]."""
        out = {}
        self._gbr_out = {}
        self._preds()
        idx = getattr(self, '_idx', None)
        if idx is None:
            idx = self._idx = {a: i for i, a in enumerate(self.order)}
        for k0, a0 in enumerate(self.order):
            ins = self.insns[a0]
            if ins.kind != 'const' or not (lo <= ins.value < hi):
                continue
            seen, steps = set(), 0
            work = [(k0 + 1, {ins.dst: ins.value}, {})]
            found = set()
            while work and steps < budget:
                k, regs, small = work.pop()
                while k < len(self.order) and regs and steps < budget:
                    key = (k, tuple(sorted(regs.items())))   # R0 not in the key: shared paths walked once
                    if key in seen:
                        break
                    seen.add(key)
                    steps += 1
                    x = self.insns[self.order[k]]
                    if x.kind == 'call' and x.slot and k + 1 < len(self.order):
                        # the delay slot runs before the call: its read still sees r0-r7 (e.g. mov.w @r4,r4)
                        self._read_step(self.insns[self.order[k + 1]], regs, small, found, a0)
                        self._read_step(x, regs, small, found, a0)
                        k += 2
                        continue
                    nxt = self._read_step(x, regs, small, found, a0)
                    if x.kind == 'xfer':
                        slot_k = k + 1 if x.slot else None
                        if slot_k is not None and slot_k < len(self.order):
                            self._read_step(self.insns[self.order[slot_k]], regs, small, found, a0)
                        tgt = idx.get(x.target) if x.target is not None else None
                        if x.text.startswith('bcc'):
                            if tgt is not None:
                                work.append((tgt, dict(regs), dict(small)))
                            k = (slot_k or k) + 1          # fall-through
                            if k < len(self.order) and self.order[k - 1] + self.insns[self.order[k - 1]].size \
                                    != self.order[k]:
                                break
                            continue
                        if tgt is not None and x.text.startswith('bra'):
                            k = tgt
                            continue
                        break                              # RTS / JMP / BRAF / unknown target
                    k = nxt if nxt is not None else k + 1
                    if k < len(self.order) and self.order[k - 1] + self.insns[self.order[k - 1]].size \
                            != self.order[k]:
                        break                              # gap: never walk into a literal pool
            for f in found:
                out.setdefault(f[0], []).append(f[1:])
        for ea, lst in self._gbr_out.items():
            out.setdefault(ea, []).extend(lst)
        for ea in out:
            out[ea] = sorted(set(out[ea]))
        return out

    def _read_step(self, x, regs, small, found, a0):
        """Apply one instruction for accesses(): record reads, update tracked registers. Returns None."""
        if x.mem is not None and x.mem[0] in regs:
            base, disp, width, op, bit = x.mem
            found.add(((regs[base] + disp) & 0xFFFFFFFF, x.addr, width, op.rstrip('+'), bit, a0))
            if op.endswith('+') and not (x.ld_dst == base):
                regs[base] += width
                return None
        if x.kind == 'opaque' and x.word is not None and x.size == 2 and (x.word >> 12) == 0 and \
                (x.word & 0xF) in (0xC, 0xD, 0xE):                               # MOV.x @(R0,Rm),Rn
            m_ = (x.word >> 4) & 0xF
            r0 = regs.get(0, small.get(0))
            if m_ in regs and r0 is not None:
                found.add(((regs[m_] + r0) & 0xFFFFFFFF, x.addr, 1 << ((x.word & 0xF) - 0xC), 'ld', None, a0))
        if x.gbr is not None and x.gbr[0] == 'set' and x.gbr[1] in regs:
            self._gbr_scan(self._idx[x.addr], regs[x.gbr[1]], self._gbr_out)
        if x.kind == 'const':
            regs.pop(x.dst, None)
            small[x.dst] = x.value
        elif x.kind == 'add':
            if x.dst in regs:
                regs[x.dst] += x.imm
            if x.dst in small:
                small[x.dst] = (small[x.dst] + x.imm) & 0xFFFFFFFF
        elif x.kind == 'mov':
            for d in (regs, small):
                if x.src in d:
                    d[x.dst] = d[x.src]
                else:
                    d.pop(x.dst, None)
        elif x.kind == 'clobber_all':
            regs.clear()
            small.clear()
        elif x.kind == 'opaque':
            for r_ in x.clob or ():
                regs.pop(r_, None)
                small.pop(r_, None)
        elif x.kind == 'call':
            for r_ in range(8):
                regs.pop(r_, None)
            small.clear()
        return None

    def _gbr_scan(self, k, value, out):
        """GBR = value set by the LDC at order[k]. Only if that LDC is in the entry block of its function
        (so it dominates the function body): record every @(disp,GBR) read up to the next GBR write or the
        next function entry. Assumes callees preserve GBR (noted as op 'gbr')."""
        self._preds()
        s = self.block_start(k)
        if self.order[s] not in self._entries:
            return
        ent = self._entries_sorted
        i = bisect.bisect_right(ent, self.order[k])
        end = ent[i] if i < len(ent) else CODE_HI
        j = k + 1
        while j < len(self.order) and self.order[j] < end:
            x = self.insns[self.order[j]]
            if x.gbr is not None:
                break
            if x.mem is not None and x.mem[0] == 16:
                out.setdefault(value + x.mem[1], []).append((x.addr, x.mem[2], 'gbr', None, self.order[k]))
            j += 1

    def const_loads(self):
        """value -> [site] for every constant-load instruction (1D / switch references)."""
        out = {}
        for ins in self.insns.values():
            if ins.kind == 'const':
                out.setdefault(ins.value, []).append(ins.addr)
        return out


def _apply(regs, ins, in_slot):
    if ins.kind == 'const':
        how = ins.text.split()[0].replace('.', '').replace('@(', '')
        how = {'movl': 'literal', 'movw': 'literal-w', 'mov': 'mov-imm'}.get(how, how)
        regs[ins.dst] = (ins.value, ins.addr, how, False, in_slot)
    elif ins.kind == 'add':
        v = regs.get(ins.dst)
        if v is None:
            return
        how = v[2] if v[2].endswith('+add') else v[2] + '+add'
        regs[ins.dst] = ((v[0] + ins.imm) & 0xFFFFFFFF, v[1], how, v[3], v[4] or in_slot)
    elif ins.kind == 'mov':
        v = regs.get(ins.src)
        if v is None:
            regs.pop(ins.dst, None)
        else:
            how = v[2] if v[2].endswith('+relay') else v[2] + '+relay'
            regs[ins.dst] = (v[0], v[1], how, v[3], v[4] or in_slot)
    elif ins.kind == 'clobber_all':
        regs.clear()
    elif ins.kind == 'opaque':
        for r in ins.clob:
            regs.pop(r, None)


# ---------------------------------------------------------------- resolver

def load_table_map(path=TABLE_MAP):
    with open(path, newline='') as f:
        return list(csv.DictReader(f))


def _hex(v):
    return int(v, 16) if v else None


_SCALE_NODES = (ast.Expression, ast.BinOp, ast.UnaryOp, ast.Constant, ast.Name, ast.Load,
                ast.Add, ast.Sub, ast.Mult, ast.Div, ast.USub, ast.UAdd)


def scale_ok(expr):
    """RomRaider-style sanity: the to-real expression parses with arithmetic only and is finite
    at x = 5. (The map has no from-real expression, so the round-trip itself is not testable.)"""
    if not expr:
        return True
    try:
        tree = ast.parse(expr, mode='eval')
        if not all(isinstance(n, _SCALE_NODES) for n in ast.walk(tree)):
            return False
        if any(isinstance(n, ast.Name) and n.id != 'x' for n in ast.walk(tree)):
            return False
        v = eval(compile(tree, '<scale>', 'eval'), {'__builtins__': {}}, {'x': 5.0})
        return v == v and abs(v) != float('inf')
    except (SyntaxError, ZeroDivisionError, TypeError, ValueError):
        return False


class Resolver:
    def __init__(self, rom=None, table_map=None, harness_csv=HARNESS_CSV):
        self.rom = rom or Rom.load()
        self.defs = table_map if table_map is not None else load_table_map()
        self.code = Code(self.rom)
        # Second decode without seeding from listed entries that the region analysis shows are labels inside a
        # function or data islands (functions.csv comes from an upstream pass): junk decoded from data never
        # provides evidence. Real labels are still reached through control flow.
        from s0_endpoints import Sym
        sym0 = Sym(self.code)
        listed = set(function_entries())
        self.false_entries = {e for e in sym0.ent_sorted if e in listed and sym0.region_start(e) != e}
        self.code = Code(self.rom, exclude=self.false_entries)
        self.ram = ram_copy(self.rom)
        self.ram_desc = {}      # ROM source address of a descriptor -> the RAM address the code uses
        self.cands = structural_candidates(self.rom)
        self.cand_by_data = {}
        for d in self.cands:
            self.cand_by_data.setdefault(d.data, []).append(d)
        self.const = self.code.const_loads()
        self.acc = self.code.accesses()
        self._stack_fallback()
        self._resolve_descriptors()
        self._ingest_harness(harness_csv)
        self._extents()

    def _stack_fallback(self):
        """Calls whose target or r4 is not a register constant: evaluate them with the stack-aware symbolic
        dataflow of s0_endpoints (spilled function pointers / descriptors). Only values every merged path agrees on
        are constants there, so nothing is guessed."""
        from s0_endpoints import Sym
        code = self.code
        sym = Sym(code)
        idx = {a: i for i, a in enumerate(code.order)}
        for c in code.calls():
            if c.routine is not None and c.r4 is not None:
                continue
            i = idx[c.call]
            ins = code.insns[c.call]
            s = code.block_start(i)
            regs = sym.simulate(s, i, sym.entry(s))
            fix = sym.fix_state_before(i)
            if fix is not None:                     # the per-function fixpoint wins where it knows more
                for k_, v_ in fix.items():
                    if v_ is not None and v_[0] == 'c' and regs.get(k_) is None:
                        regs[k_] = v_
            if c.routine is None and ins.reg is not None:
                t = regs.get(ins.reg)
                if t is not None and t[0] == 'c' and isinstance(t[1], int) and t[1] < CODE_HI:
                    c.routine, c.via_stack = t[1], True
            if c.r4 is None:
                if ins.slot and i + 1 < len(code.order):
                    sym.step(regs, code.insns[code.order[i + 1]])
                v = regs.get(4)
                if v is not None and v[0] == 'c' and isinstance(v[1], int):
                    c.r4, c.how, c.via_stack = v[1], 'stack-dataflow', True

    # descriptors reached by a call to a known lookup routine
    def _resolve_descriptors(self):
        self.desc = {}          # addr -> Descriptor (reviewed routine only)
        self.desc_calls = {}    # addr -> [CallRef]
        self.unreviewed = {}    # data addr -> [(CallRef, routine)]  calls to unreviewed routines
        cand_at = {}
        for d in self.cands:
            cand_at.setdefault(d.addr, []).append(d)
        self.anomalies = []     # calls to a usable lookup routine whose r4 is not a well-formed descriptor
        self.implicit = {}      # data addr -> [CallRef] to implicit-axis routines (data pointer in r4)
        self.target_unknown = {}  # descriptor addr -> [CallRef] with r4 = descriptor, call target not constant
        for c in self.code.calls():
            if c.r4 is None or c.routine in NOT_LOOKUP:
                continue
            if c.routine is None:
                for d in cand_at.get(c.r4, []):
                    self.target_unknown.setdefault(d.addr, []).append(c)
                continue
            sig = ROUTINES.get(c.routine)
            usable = sig is not None and sig['review'] in ('hand', 'auto') and (
                sig_layout(sig) is not None or sig.get('layout') == 'implicit')
            if not usable:
                for d in cand_at.get(c.r4, []):
                    self.unreviewed.setdefault(d.data, []).append((c, c.routine))
                continue
            if sig.get('layout') == 'implicit':
                self.implicit.setdefault(c.r4, []).append(c)
                continue
            d = next((x for x in cand_at.get(c.r4, []) if x.layout == sig_layout(sig)), None)
            if d is None and self.ram and self.ram[0] <= c.r4 < self.ram[1]:
                d = self.ram_descriptor(c.r4, sig_layout(sig))
                if d is not None:
                    c.via_ram = True
            if d is None:
                self.anomalies.append(c)
                continue
            if c.in_slot and c.how.startswith('literal'):
                # OPEN_QUESTIONS_PLAN.md section 1.1: PC-relative load in a delay slot is a hard stop
                raise SystemExit('delay-slot gate: PC-relative load in the slot of %#x' % c.call)
            self.desc.setdefault(d.addr, d)
            self.desc_calls.setdefault(d.addr, []).append(c)
        self.by_data = {}
        for d in self.desc.values():
            self.by_data.setdefault(d.data, []).append(d)

    def siblings(self, row, a, max_stride=16):
        """Resolved tables with the same shape whose data lie a whole number of table sizes from a (within
        max_stride tables): evidence for a computed data pointer (base + k * size). Hint only."""
        try:
            n = (_hex_or_int(row['sizex']) or 1) * (_hex_or_int(row['sizey']) or 1) * WIDTH[row['storagetype']]
        except KeyError:
            return []
        out = []
        for d in self.desc.values():
            if d.nx * d.ny * WIDTH.get(self.cell_type(d.addr) or '', 0) == n and d.data != a \
                    and abs(d.data - a) % n == 0 and abs(d.data - a) // n <= max_stride:
                out.append(d.data)
        return sorted(set(out))

    def ram_descriptor(self, ram_addr, layout):
        """Descriptor at a RAM address inside the start-up copy, read from its ROM source (its initial value)."""
        lo, hi, src = self.ram
        d = read_descriptor(self.rom, ram_addr - lo + src, layout)
        if not plausible(d):
            return None
        self.ram_desc[d.addr] = ram_addr
        return d

    def _ingest_harness(self, path):
        """Section 7: rows from the harness become references with provenance 'harness:<method>' only if
        the descriptor is well-formed for the routine's layout, its data pointer equals the row's data, and
        the routine has a usable signature. Otherwise the table gets HARNESS_DISAGREES. Never invents rows."""
        self.harness_rows, self.harness_bad = 0, {}
        if not path or not os.path.exists(path):
            return
        cand_at = {}
        for d in self.cands:
            cand_at.setdefault(d.addr, []).append(d)
        with open(path, newline='') as f:
            for r in csv.DictReader(f):
                self.harness_rows += 1
                site, da, rt = int(r['site'], 16), int(r['descriptor'], 16), int(r['routine'], 16)
                data = int(r['data'], 16) if r['data'] else None
                c = CallRef(site, rt, da, None, 'harness', provenance='harness:' + (r['method'] or '?'))
                sig = ROUTINES.get(rt)
                if sig is not None and sig.get('layout') == 'implicit' and sig['review'] in ('hand', 'auto'):
                    if data not in (None, da):
                        self.harness_bad.setdefault(data, []).append('data %#x != r4 %#x' % (data, da))
                    else:
                        self.implicit.setdefault(da, []).append(c)
                    continue
                lay = sig_layout(sig) if sig and sig['review'] in ('hand', 'auto') else None
                d = next((x for x in cand_at.get(da, []) if x.layout == lay), None) if lay else None
                if d is None and lay and self.ram and self.ram[0] <= da < self.ram[1]:
                    d = self.ram_descriptor(da, lay)
                why = ('routine %#x has no usable signature' % rt if lay is None else
                       'descriptor %#x not well-formed for layout %s' % (da, lay) if d is None else
                       'descriptor data %#x != row data %#x' % (d.data, data) if data is not None and d.data != data
                       else None)
                if why:
                    key = data if data is not None else (d.data if d else da)
                    self.harness_bad.setdefault(key, []).append(why)
                    continue
                self.desc.setdefault(d.addr, d)
                self.desc_calls.setdefault(d.addr, []).append(c)
        self.by_data = {}
        for d in self.desc.values():
            self.by_data.setdefault(d.data, []).append(d)

    def array_base_loads(self, d):
        """Constant loads of d or of a lower descriptor in the same contiguous run (same kind) that are not
        the r4 of a resolved lookup call: candidate array bases that may reach d by a computed index."""
        if not hasattr(self, '_run_used'):
            self._run_used = {c.r4_site for cs in self.desc_calls.values() for c in cs}
            self._cand_kind = {(x.addr, x.layout) for x in self.cands}
        out, a = [], d.addr
        while (a, d.layout) in self._cand_kind:
            out += [st for st in self.const.get(a, []) if st not in self._run_used]
            a -= d.size
        return out

    def routine_of(self, desc_addr):
        return sorted({c.routine for c in self.desc_calls[desc_addr]})

    def _sig_field(self, desc_addr, key):
        ts = {ROUTINES[r].get(key) for r in self.routine_of(desc_addr)}
        return ts.pop() if len(ts) == 1 else None

    def cell_type(self, desc_addr):
        return self._sig_field(desc_addr, 'cell')

    def axes(self, d):
        """[(addr, n, storage type)] for the descriptor's axes (type None when routines disagree)."""
        out = [(d.x_axis, d.nx, self._sig_field(d.addr, 'x_axis'))]
        if d.kind == '3D':
            out.append((d.y_axis, d.ny, self._sig_field(d.addr, 'y_axis')))
        return out

    def _extents(self):
        """Resolved objects: (lo, hi, shape) for data, axes and descriptors."""
        self.objects = []
        for d in self.desc.values():
            ct = self.cell_type(d.addr)
            w = WIDTH.get(ct, 1)
            self.objects.append((d.data, d.data + d.nx * d.ny * w, ('data', d.kind, d.nx, d.ny, ct)))
            for p, n, t in self.axes(d):
                self.objects.append((p, p + n * WIDTH.get(t, 1), ('axis', n, t)))
            self.objects.append((d.addr, d.addr + d.size, ('desc', d.addr)))
        for a in self.implicit:
            n, ct = self.implicit_shape(a)
            if n:
                self.objects.append((a, a + n * WIDTH.get(ct, 1), ('data', '2D', n, 1, ct)))

    def implicit_shape(self, a):
        """(n, cell type) agreed by every implicit-axis routine called with data a, else (None, None)."""
        shapes = {(int(ROUTINES[c.routine]['n']), ROUTINES[c.routine]['cell']) for c in self.implicit.get(a, [])}
        return shapes.pop() if len(shapes) == 1 else (None, None)

    def verdict(self, row):
        t, st = row['type'], row['storagetype']
        a = int(row['storageaddress'], 16)
        v = Verdict(row['name'], a, t, st)
        bad, unres = [], []
        if self.rom.b[0x37C51:0x37C59] != b'LF79103P' or self.rom.b.count(b'LF79103P') != 1:
            bad.append('BASELINE:ID')
        if not (0 <= a < len(self.rom.b)):
            bad.append('BASELINE:RANGE')
        if not scale_ok(row.get('scaling_expression', '')):
            bad.append('BASELINE:SCALE')
        if a in self.harness_bad:
            bad.append('HARNESS_DISAGREES')
            v.notes.append('HARNESS:' + ' | '.join(self.harness_bad[a]))
        if is_dtc_pair(row):
            self._verdict_dtc_pair(row, a, v, bad, unres)
        elif t in ('2D', '3D'):
            self._verdict_table(row, a, v, bad, unres)
        else:
            self._verdict_scalar(row, a, v, bad, unres)
        v.reasons = bad + unres
        v.verdict = 'MISMATCH' if bad else ('UNRESOLVED' if unres else 'VERIFIED')
        if v.verdict == 'VERIFIED':
            v.ghidra = self.ghidra_checked(v)
        return v

    def ghidra_checked(self, v):
        """True when every instruction the verdict depends on decodes the same in Ghidra (s0_crosscheck.csv) and
        every routine it uses decodes the same in Ghidra and Capstone (s0_crosscheck_routines.csv)."""
        if not hasattr(self, '_xc'):
            self._xc = load_crosscheck()
        agree, routines = self._xc
        if not agree:
            return False
        sites = self.evidence_sites(v)
        return bool(sites) and sites <= agree and all(r in routines for r in v.routines)

    def _verdict_table(self, row, a, v, bad, unres):
        t, st = row['type'], row['storagetype']
        descs = self.by_data.get(a, [])
        if a in self.implicit:
            self._verdict_implicit(row, a, v, bad, descs)
            if not descs:
                return
        if not descs:
            inside = [o for o in self.objects if o[0] < a < o[1] or (o[0] == a and o[2][0] != 'data')]
            if inside:
                bad.append('OFFSET_INTO_OBJECT')
            elif a in self.unreviewed:
                unres.append('ROUTINE_UNREVIEWED')
                v.routines = sorted({r for _, r in self.unreviewed[a]})
            elif a in self.cand_by_data:
                ds = [d for d in self.cand_by_data[a] if d.kind == t] or self.cand_by_data[a]
                v.descriptors = sorted(d.addr for d in ds)
                tu = [c for d in ds for c in self.target_unknown.get(d.addr, [])]
                base = [st for d in ds for st in self.array_base_loads(d)]
                if tu:
                    unres.append('TARGET_UNKNOWN')
                    v.calls = sorted(c.call for c in tu)
                elif base:
                    unres.append('ARRAY_MEMBER')
                    v.calls = sorted(set(base))
                else:
                    unres.append('DESC_UNREFERENCED')
            else:
                unres.append('NO_DESCRIPTOR')
                direct = self.const.get(a, [])
                if direct:
                    v.notes.append('DATA_LOADED_DIRECTLY:' + ' '.join('%#x' % x for x in sorted(direct)))
                sib = self.siblings(row, a)
                if sib:
                    v.notes.append('SIBLINGS:' + ' '.join('%#x' % x for x in sib))
            return
        v.descriptors = sorted(d.addr for d in descs)
        v.calls = sorted(c.call for d in descs for c in self.desc_calls[d.addr])
        if any(d.addr in self.ram_desc for d in descs):
            v.notes.append('RAM_COPY:' + ' '.join('%#x<-%#x' % (self.ram_desc[d.addr], d.addr) for d in descs
                                                  if d.addr in self.ram_desc))
        prov = sorted({c.provenance for d in descs for c in self.desc_calls[d.addr]})
        if prov != ['direct']:
            v.notes.append('PROVENANCE:' + ','.join(prov))
        v.routines = sorted({r for d in descs for r in self.routine_of(d.addr)})
        shapes = {(d.kind, d.nx, d.ny, self.cell_type(d.addr)) for d in descs}
        if len(shapes) > 1:
            bad.append('DESC_CONFLICT')
        # Same data read through different axis copies (e.g. two sensors sharing one output table): use the
        # descriptor whose axes match the definition; note the others (an axis edit would not reach them).
        ax_def, ay_def = _hex(row['axis_x_address']), _hex(row['axis_y_address'])
        if len({(d.x_axis, d.y_axis) for d in descs}) > 1:
            want = (ax_def, ay_def) if descs[0].kind == '3D' else (ay_def or ax_def, None)
            match = [d for d in descs if (d.x_axis, d.y_axis) == want]
            if not match:
                bad.append('DESC_CONFLICT')
            else:
                descs = match + [d for d in descs if d not in match]
                main_axes = self.axes(descs[0])
                for o in descs[len(match):]:
                    for ap, an, at in self.axes(o):
                        if ap in (descs[0].x_axis, descs[0].y_axis) or at is None:
                            continue
                        vals = [self.rom.cell(ap + WIDTH[at] * k, at) for k in range(an)]
                        same = any(vals == [self.rom.cell(q + WIDTH[u] * k, u) for k in range(m)]
                                   for q, m, u in main_axes if m == an and u == at)
                        v.notes.append('ALSO_READ_WITH_AXIS:%#x%s' % (ap, ' (identical values)' if same else ''))
        d = descs[0]
        ct = self.cell_type(d.addr)
        v.cell_type_rom = ct or ''
        if ct is None:
            bad.append('DESC_CONFLICT')
        if t != d.kind:
            bad.append('KIND')
        sx, sy = _hex_or_int(row['sizex']), _hex_or_int(row['sizey'])
        ax, ay = _hex(row['axis_x_address']), _hex(row['axis_y_address'])
        if d.kind == '3D':
            if (sx, sy) != (d.nx, d.ny):
                bad.append('DIMS')
            for want, have in ((ax, d.x_axis), (ay, d.y_axis)):
                if want is None:
                    v.notes.append('DEF_AXIS_MISSING:%#x' % have)
                elif want != have:
                    bad.append('AXIS_ADDR')
        else:
            if sy != d.nx or sx not in (None, 1):
                bad.append('DIMS')
            if (ay or ax) is None:
                v.notes.append('DEF_AXIS_MISSING:%#x' % d.x_axis)
            elif (ay or ax) != d.x_axis:
                bad.append('AXIS_ADDR')
        if ct and ct.startswith('any'):
            if WIDTH.get(st) != WIDTH[ct]:
                bad.append('CELL_TYPE')
            v.notes.append('SIGN_BY_CALLER')
        elif ct and st != ct:
            bad.append('CELL_TYPE')
        v.review = 'hand' if all(ROUTINES[r]['review'] == 'hand' for r in v.routines) else 'auto'
        w = WIDTH.get(ct or st, 1)
        lo, hi = d.data, d.data + d.nx * d.ny * w
        v.data_extent = (lo, hi)
        axes = self.axes(d)
        if any(t is None for _, _, t in axes):
            bad.append('DESC_CONFLICT')
            axes = [(p, n, t or 'uint8') for p, n, t in axes]
        if any(p % min(WIDTH[t], 2) for p, _, t in axes) or lo % min(w, 2):
            bad.append('ALIGN')     # SH-2A word/long accesses must be aligned
        if not in_cal(lo, hi - lo) or not all(AXIS_ROM[0] <= p and p + n * WIDTH[t] <= AXIS_ROM[1]
                                              for p, n, t in axes):
            bad.append('EXTENT')
        else:
            for p, n, t in axes:
                vals = [self.rom.cell(p + WIDTH[t] * k, t) for k in range(n)]
                if any(x > y for x, y in zip(vals, vals[1:])):
                    bad.append('AXIS_ORDER')
                    break
        mine = ('data', d.kind, d.nx, d.ny, ct)
        for olo, ohi, shape in self.objects:
            if olo < hi and lo < ohi and not (olo == lo and ohi == hi and shape == mine):
                bad.append('OVERLAP')
                break

    def _verdict_implicit(self, row, a, v, bad, descs):
        """2D table read by an implicit-axis routine (data pointer in r4, axis fixed by the routine)."""
        calls = self.implicit[a]
        v.calls = sorted({c.call for c in calls})
        v.routines = sorted({c.routine for c in calls})
        v.review = 'hand' if all(ROUTINES[r]['review'] == 'hand' for r in v.routines) else 'auto'
        n, ct = self.implicit_shape(a)
        v.notes.append('AXIS_IMPLICIT')
        prov = sorted({c.provenance for c in calls})
        if prov != ['direct']:
            v.notes.append('PROVENANCE:' + ','.join(prov))
        if n is None:
            bad.append('DESC_CONFLICT')
            return
        for d in descs:   # also reached through a descriptor: both must agree
            if (d.kind, d.nx, self.cell_type(d.addr)) != ('2D', n, ct):
                bad.append('DESC_CONFLICT')
        if descs:
            return
        v.cell_type_rom = ct
        if row['type'] != '2D':
            bad.append('KIND')
        if _hex_or_int(row['sizey']) != n or _hex_or_int(row['sizex']) not in (None, 1):
            bad.append('DIMS')
        if row['axis_x_address'] or row['axis_y_address']:
            bad.append('AXIS_ADDR')          # the def names a ROM axis the code never reads
        if row['storagetype'] != ct:
            bad.append('CELL_TYPE')
        lo, hi = a, a + n * WIDTH[ct]
        v.data_extent = (lo, hi)
        if lo % min(WIDTH[ct], 2):
            bad.append('ALIGN')
        if not in_cal(lo, hi - lo):
            bad.append('EXTENT')
        mine = ('data', '2D', n, 1, ct)
        for olo, ohi, shape in self.objects:
            if olo < hi and lo < ohi and not (olo == lo and ohi == hi and shape == mine):
                bad.append('OVERLAP')
                break

    def read_bases(self, a):
        """Constant base values the code used for its reads of address a (from each read's base load)."""
        out = set()
        for site, width, op, bit, load in self.acc.get(a, []):
            ins = self.code.insns.get(load)
            if ins is not None and ins.kind == 'const' and op != 'gbr':
                out.add(ins.value)
        return out

    def bitmap_extent(self, base):
        """Largest offset read from base by reads whose own base load was base (the observed bitmap extent)."""
        offs = [ea - base for ea, lst in self.acc.items() if 0 <= ea - base < 0x400
                for x in lst if self.code.insns.get(x[4]) is not None and self.code.insns[x[4]].kind == 'const'
                and self.code.insns[x[4]].value == base]
        return max(offs) if offs else None

    def dtc_bitmaps(self, stride):
        """(enable base, fail-safe base) pairs: constant-loaded addresses the code reads at offset 0 whose
        difference is the definitions' stride (the code's own pairing of the two bitmaps)."""
        if not hasattr(self, '_dtc_bm'):
            self._dtc_bm = {}
        if stride not in self._dtc_bm:
            bases = {x for x in self.const if x in self.acc and CAL[0] <= x < CAL[1]}
            self._dtc_bm[stride] = sorted((e, e + stride) for e in bases if e + stride in bases)
        return self._dtc_bm[stride]

    def _verdict_dtc_pair(self, row, a, v, bad, unres):
        """DTC switch pair (definitions: 3D uint8 2x1, single-byte mask, skipCells): one bit in the DTC-enable
        bitmap at a and the same bit in the fail-safe bitmap at a + skipCells + 1. VERIFIED when the code loads
        two bitmap bases exactly one stride apart (both read at offset 0), a and its pair lie inside the extents
        the code reads from those bases, and both bytes are read by the code."""
        stride = int(row['skipCells']) + 1
        mask = int(row['mask'], 16)
        b = a + stride
        v.data_extent = (a, a + 1)
        v.review = 'own'
        v.read_addrs = [a, b]
        if mask == 0 or mask & (mask - 1):
            bad.append('MASK')
        cover = []
        for e, f in self.dtc_bitmaps(stride):
            if e <= a and f <= b:
                ext_e, ext_f = self.bitmap_extent(e), self.bitmap_extent(f)
                if ext_e is not None and ext_f is not None and a - e <= ext_e and b - f <= ext_f:
                    cover.append((e, f, ext_e, ext_f))
        if not cover:
            unres.append('OUTSIDE_OBSERVED_EXTENT')    # no pair of bitmap bases whose read extents cover a and b
            return
        if len(cover) > 1:
            bad.append('DESC_CONFLICT')                # two candidate bitmap pairs: ambiguous
        e, f, ext_e, ext_f = cover[0]
        v.descriptors = [e, f]
        ea, fa = self.acc.get(a, []), self.acc.get(b, [])
        v.calls = sorted({x[0] for x in ea + fa})
        bit = mask.bit_length() - 1
        tested = sorted({'enable' if x in ea else 'fail-safe' for x in ea + fa if x[2] == 'bit' and x[3] == bit})
        v.notes.append('DTC_PAIR:enable %#x+%d (extent %s), fail-safe %#x+%d (extent %s), mask %#04x' % (
            e, a - e, ext_e, f, b - f, ext_f, mask))
        if tested:
            v.notes.append('BIT_TESTED:' + ','.join(tested))
        if not ea or not fa:
            unres.append('NO_ACCESS_FOUND')

    def _verdict_scalar(self, row, a, v, bad, unres):
        """1D / BitwiseSwitch (section 6.3): a direct read at exactly the address with the storage width."""
        v.read_addrs = [a]
        st = row['storagetype']
        want = 1 if st == 'bit' else WIDTH.get(st)
        acc = self.acc.get(a, [])
        v.calls = sorted({x[0] for x in acc}) or sorted(self.const.get(a, []))
        if any(o[0] < a < o[1] for o in self.objects):
            bad.append('OFFSET_INTO_OBJECT')
        if acc:
            widths = {x[1] for x in acc}
            v.notes.append('ACCESS:' + ','.join(sorted({'%s%d' % (x[2], x[1]) for x in acc})))
            bits = sorted({x[3] for x in acc if x[2] == 'bit'})
            if bits:
                v.notes.append('BITS:' + ','.join(map(str, bits)))
            if want not in widths:
                bad.append('ACCESS_WIDTH')
            elif len(widths) > 1:
                v.notes.append('MIXED_WIDTH')
            v.review = 'own'
        elif self.const.get(a):
            unres.append('NO_ACCESS_FOUND')
        else:
            unres.append('NO_REFERENCE')

    def evidence_class(self, v):
        """'static+ghidra' (static chain, Ghidra cross-checked), 'static' (static chain, not cross-checked),
        'emulator-only' (VERIFIED only through harness rows: no static reference); '' when not VERIFIED."""
        if v.verdict != 'VERIFIED':
            return ''
        if v.ghidra:
            return 'static+ghidra'
        return 'static' if self.evidence_sites(v) else 'emulator-only'

    def evidence_sites(self, v):
        """Instruction addresses a VERIFIED verdict depends on (S0_DESCRIPTOR_RESOLVER.md section 8): for each
        direct call, the r4 and call-target loads, the call block up to the delay slot; for 1D, the reads and the
        loads of their base. Routine bodies are covered separately (hand-reviewed routines)."""
        out = set()
        code = self.code
        idx = getattr(self, '_idx', None)
        if idx is None:
            idx = self._idx = {a: i for i, a in enumerate(code.order)}
        calls = [c for d in v.descriptors for c in self.desc_calls.get(d, [])] + list(
            self.implicit.get(v.storageaddress, []))
        for c in calls:
            if c.provenance != 'direct' or c.call not in idx:
                continue
            i = idx[c.call]
            s = code.block_start(i)
            for k in range(s, min(i + 2, len(code.order))):
                out.add(code.order[k])
            out |= {x for x in (c.r4_site, c.target_site) if x is not None}
        for ra in v.read_addrs:
            for site, _, _, _, load in self.acc.get(ra, []):
                out |= {site, load}
        return out

    def verdicts(self):
        return [self.verdict(r) for r in self.defs]


def is_dtc_pair(row):
    """DTC enable / fail-safe switch pair as the definitions encode it."""
    return (row['type'] == '3D' and row['storagetype'] == 'uint8' and (row.get('sizex') or '').strip() == '2'
            and (row.get('sizey') or '').strip() == '1' and len((row.get('mask') or '').strip()) == 2
            and (row.get('skipCells') or '').strip().isdigit())


def _hex_or_int(s):
    s = (s or '').strip()
    if not s:
        return None
    return int(s, 16) if s.lower().startswith('0x') else int(s)


# ---------------------------------------------------------------- output

def _h(v):
    return '' if v is None else '%#x' % v


def write_reports(res, outdir):
    os.makedirs(outdir, exist_ok=True)
    vs = res.verdicts()
    with open(os.path.join(outdir, 's0_verdicts.csv'), 'w', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['storageaddress', 'name', 'type', 'storagetype', 'verdict', 'reasons', 'descriptors',
                    'call_sites', 'routines', 'cell_type_rom', 'data_lo', 'data_hi', 'decoders', 'notes',
                    'rom_sha256', 'resolver', 'evidence'])
        for v in sorted(vs, key=lambda v: (v.storageaddress, v.name)):
            w.writerow([_h(v.storageaddress), v.name, v.type, v.storagetype, v.verdict, ';'.join(v.reasons),
                        ' '.join(map(_h, v.descriptors)), ' '.join(map(_h, v.calls)),
                        ' '.join(map(_h, v.routines)), v.cell_type_rom,
                        _h(v.data_extent[0]) if v.data_extent else '', _h(v.data_extent[1]) if v.data_extent else '',
                        (DECODERS[v.review] + ('+ghidra' if v.ghidra else '') +
                         ('+emulator' if any(n.startswith('PROVENANCE:') for n in v.notes) else ''))
                        if v.verdict == 'VERIFIED' else '', ';'.join(v.notes),
                        res.rom.sha256, VERSION, res.evidence_class(v)])
    with open(os.path.join(outdir, 's0_descriptors.csv'), 'w', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['descriptor', 'layout', 'kind', 'nx', 'ny', 'x_axis', 'y_axis', 'data', 'routines',
                    'cell_type', 'x_axis_type', 'y_axis_type', 'defined'])
        defined = {int(r['storageaddress'], 16) for r in res.defs}
        for a in sorted(res.desc):
            d = res.desc[a]
            ax = res.axes(d)
            w.writerow([_h(a), d.layout, d.kind, d.nx, d.ny if d.kind == '3D' else '', _h(d.x_axis), _h(d.y_axis),
                        _h(d.data), ' '.join(map(_h, res.routine_of(a))), res.cell_type(a) or '', ax[0][2] or '',
                        (ax[1][2] or '') if len(ax) > 1 else '', int(d.data in defined)])
    with open(os.path.join(outdir, 's0_references.csv'), 'w', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['call_site', 'routine', 'descriptor', 'r4_site', 'how', 'in_delay_slot', 'abi_assumed',
                    'provenance'])
        for a in sorted(res.desc_calls):
            for c in sorted(res.desc_calls[a], key=lambda c: c.call):
                w.writerow([_h(c.call), _h(c.routine), _h(a), _h(c.r4_site), c.how, int(c.in_slot), int(c.abi),
                            c.provenance])
        for a in sorted(res.implicit):          # implicit-axis curves: r4 is the data pointer itself
            for c in sorted(res.implicit[a], key=lambda c: c.call):
                w.writerow([_h(c.call), _h(c.routine), _h(a), _h(c.r4_site), c.how, int(c.in_slot), int(c.abi),
                            c.provenance + '-implicit'])
    write_harness_requests(res, vs, os.path.join(outdir, 's0_harness_requests.csv'))
    import s0_endpoints
    s0_endpoints.write(res, outdir)
    return vs


PLAN_ITEMS = os.path.join(FINDINGS, 'data', 'open_questions_items.csv')
VERDICTS_CSV_DEFAULT = os.path.join(FINDINGS, 'data', 's0_verdicts.csv')   # read by write_pipeline S0CsvResolver
HARNESS_REASONS = ('TARGET_UNKNOWN', 'ARRAY_MEMBER', 'DESC_UNREFERENCED', 'NO_DESCRIPTOR', 'NO_ACCESS_FOUND',
                   'NO_REFERENCE')


def plan_items_by_addr():
    out = {}
    with open(PLAN_ITEMS, newline='') as f:
        for r in csv.DictReader(f):
            try:
                out.setdefault(int(r['addr'], 16), []).append(r['id'])
            except ValueError:
                pass
    return out


def write_harness_requests(res, vs, path):
    """S0_DESCRIPTOR_RESOLVER.md section 7: what S0 cannot resolve statically, for the harness thread.
    Rows: one per UNRESOLVED table with a harness-relevant reason, plus calls to a lookup routine whose r4
    is not a ROM descriptor (e.g. a descriptor built in RAM). Plan-item rows first."""
    items = plan_items_by_addr()
    rows = []
    for v in vs:
        reason = next((r for r in v.reasons if r in HARNESS_REASONS), None)
        if v.verdict != 'UNRESOLVED' or reason is None:
            continue
        rows.append([_h(v.storageaddress), ' '.join(map(_h, v.descriptors)), reason, ' '.join(map(_h, v.calls)),
                     ' '.join(map(_h, v.routines)), ' '.join(items.get(v.storageaddress, [])), v.name,
                     ';'.join(v.notes)])
    for c in sorted(res.anomalies, key=lambda c: c.call):
        rows.append(['', _h(c.r4), 'NON_ROM_DESCRIPTOR' if c.r4 >= 0x80000000 else 'MALFORMED_DESCRIPTOR',
                     _h(c.call), _h(c.routine), '', '', 'r4 from %s at %s' % (c.how, _h(c.r4_site))])
    rows.sort(key=lambda r: (r[5] == '', r[2], r[0], r[3]))
    with open(path, 'w', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['data', 'descriptors', 'reason', 'sites', 'routines', 'plan_items', 'name', 'notes'])
        w.writerows(rows)


def main(argv):
    if len(argv) < 2 or argv[1] not in ('report', 'resolve'):
        print(__doc__)
        return 2
    res = Resolver()
    if res.rom.sha256 != STOCK_SHA256:
        print('note: image is not the stock LF79103P read (sha256 %s)' % res.rom.sha256, file=sys.stderr)
    if argv[1] == 'report':
        out = argv[argv.index('--out') + 1] if '--out' in argv else os.path.join(FINDINGS, 'data')
        vs = write_reports(res, out)
        counts = {}
        for v in vs:
            counts[v.verdict] = counts.get(v.verdict, 0) + 1
        print(' '.join('%s=%d' % kv for kv in sorted(counts.items())))
        return 0
    a = int(argv[2], 16)
    rows = [r for r in res.defs if int(r['storageaddress'], 16) == a] or [
        {'name': '(no definition)', 'type': '3D', 'storagetype': '', 'storageaddress': argv[2], 'sizex': '',
         'sizey': '', 'axis_x_address': '', 'axis_y_address': '', 'scaling_expression': ''}]
    for r in rows:
        v = res.verdict(r)
        print('%s %#x %s: %s %s' % (v.type, a, v.name, v.verdict, ';'.join(v.reasons)))
        print('  descriptors %s  calls %s  routines %s  cell %s' % (
            ' '.join(map(_h, v.descriptors)), ' '.join(map(_h, v.calls)), ' '.join(map(_h, v.routines)),
            v.cell_type_rom))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
