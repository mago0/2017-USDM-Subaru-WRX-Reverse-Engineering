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
import ast, csv, hashlib, os, struct, sys
from dataclasses import dataclass, field

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import s0_decode as dec            # noqa: E402
from s0_routines import ROUTINES  # noqa: E402

VERSION = 's0-m1'
# references: own decoder (s0_decode.py); routine signatures: human review of a Capstone window.
# Ghidra cross-decode of sites and routines is milestone M5.
DECODERS = 'own+capstone-review'
FINDINGS = os.path.dirname(HERE)
TABLE_MAP = os.path.join(FINDINGS, 'LF79103P_table_map.csv')
FUNCTIONS = os.path.join(FINDINGS, 'data', 'functions.csv')
STOCK_SHA256 = '815a18b51a38e90e8af8c1dabbf6cfeeb3e989ffe5c566f4bb68e7b95b9d9dab'
CAL = (0x10000, 0x66000)            # calibration data (memory_map.md, "Calibration block")
DESC_SCAN = (0x60000, 0x74000)      # where descriptor candidates are scanned for
CODE_HI = 0x1F0000                  # live vector table starts here
WIDTH = {'int8': 1, 'uint8': 1, 'int16': 2, 'uint16': 2, 'int32': 4, 'uint32': 4}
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

    @property
    def size(self):
        return 20 if self.kind == '3D' else 12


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


def read_descriptor(rom, a, kind):
    if a < 0 or a + (20 if kind == '3D' else 12) > len(rom.b):
        return None
    if kind == '3D':
        h0, h2 = rom.u32(a), rom.u32(a + 8)
        return Descriptor(a, '3D', h2 >> 24, h0 >> 24, rom.u32(a + 12), rom.u32(a + 4), rom.u32(a + 16),
                          (h0 & 0xFFFFFF) == 0 and (h2 & 0xFFFFFF) == 0)
    h0 = rom.u32(a)
    return Descriptor(a, '2D', h0 >> 24, 1, rom.u32(a + 4), None, rom.u32(a + 8), (h0 & 0xFFFFFF) == 0)


def in_cal(a, n=1):
    return CAL[0] <= a and a + n <= CAL[1]


def structural_candidates(rom):
    """Section 5.1: word-aligned 2D/3D descriptor candidates in DESC_SCAN. Hints only."""
    out = []
    for a in range(DESC_SCAN[0], DESC_SCAN[1], 4):
        for kind in ('3D', '2D'):
            d = read_descriptor(rom, a, kind)
            if not d.pad_ok or not (2 <= d.nx <= 64) or not in_cal(d.data):
                continue
            axes = [d.x_axis] + ([d.y_axis] if kind == '3D' else [])
            if kind == '3D' and not (2 <= d.ny <= 64):
                continue
            if all(ax % 2 == 0 and in_cal(ax, 2) for ax in axes):
                out.append(d)
    return out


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

    def __init__(self, rom):
        self.rom = rom
        entries = function_entries()
        bounds = set(entries)
        for _ in range(2):      # pass 2 re-sweeps with pass-1 branch/call targets as boundaries
            self.insns = {}
            for lo, hi in code_ranges(entries):
                self.insns.update(dec.sweep(rom.b, lo, hi, bounds))
            self.targets = set(entries)
            for ins in self.insns.values():
                if ins.target is not None:
                    self.targets.add(ins.target)
            bounds = set(self.targets)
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
            self._entries = set(function_entries())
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

    def entry_state(self, j, depth=6):
        """Constant registers known on entry to the block at index j: the values on which every
        predecessor edge agrees. Unknown predecessors (function entries, computed jumps, the
        depth limit) give an empty state."""
        if depth <= 0 or j <= 0:
            return {}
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
        else:                                                 # plain fall-through into a target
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
        else:
            routine, t_abi = call.target, False
        if call.slot and i + 1 < len(self.order):
            _apply(regs, self.insns[self.order[i + 1]], True)
        r4 = regs.get(4)
        if r4 is None:
            return CallRef(call.addr, routine, None, None, 'unknown', t_abi)
        return CallRef(call.addr, routine, r4[0], r4[1], r4[2], r4[3] or t_abi, r4[4])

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
    def __init__(self, rom=None, table_map=None):
        self.rom = rom or Rom.load()
        self.defs = table_map if table_map is not None else load_table_map()
        self.code = Code(self.rom)
        self.cands = structural_candidates(self.rom)
        self.cand_by_data = {}
        for d in self.cands:
            self.cand_by_data.setdefault(d.data, []).append(d)
        self.const = self.code.const_loads()
        self._resolve_descriptors()
        self._extents()

    # descriptors reached by a call to a known lookup routine
    def _resolve_descriptors(self):
        self.desc = {}          # addr -> Descriptor (reviewed routine only)
        self.desc_calls = {}    # addr -> [CallRef]
        self.unreviewed = {}    # data addr -> [(CallRef, routine)]  calls to unreviewed routines
        cand_at = {}
        for d in self.cands:
            cand_at.setdefault(d.addr, []).append(d)
        for c in self.code.calls():
            if c.r4 is None or c.routine is None:
                continue
            sig = ROUTINES.get(c.routine)
            if sig is None:
                for d in cand_at.get(c.r4, []):
                    self.unreviewed.setdefault(d.data, []).append((c, c.routine))
                continue
            if c.in_slot and c.how.startswith('literal'):
                # OPEN_QUESTIONS_PLAN.md section 1.1: PC-relative load in a delay slot is a hard stop
                raise SystemExit('delay-slot gate: PC-relative load in the slot of %#x' % c.call)
            d = read_descriptor(self.rom, c.r4, sig['kind'])
            if d is None:
                continue
            if not sig['reviewed']:
                self.unreviewed.setdefault(d.data, []).append((c, c.routine))
                continue
            self.desc.setdefault(d.addr, d)
            self.desc_calls.setdefault(d.addr, []).append(c)
        self.by_data = {}
        for d in self.desc.values():
            self.by_data.setdefault(d.data, []).append(d)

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
        if t in ('2D', '3D'):
            self._verdict_table(row, a, v, bad, unres)
        else:
            sites = self.const.get(a, [])
            v.calls = sites
            unres.append('WIDTH_PENDING' if sites else 'NO_REFERENCE')
        v.reasons = bad + unres
        v.verdict = 'MISMATCH' if bad else ('UNRESOLVED' if unres else 'VERIFIED')
        return v

    def _verdict_table(self, row, a, v, bad, unres):
        t, st = row['type'], row['storagetype']
        descs = self.by_data.get(a, [])
        if not descs:
            inside = [o for o in self.objects if o[0] < a < o[1] or (o[0] == a and o[2][0] != 'data')]
            if inside:
                bad.append('OFFSET_INTO_OBJECT')
            elif a in self.unreviewed:
                unres.append('ROUTINE_UNREVIEWED')
                v.routines = sorted({r for _, r in self.unreviewed[a]})
            elif a in self.cand_by_data:
                unres.append('DESC_UNREFERENCED')
                v.descriptors = sorted(d.addr for d in self.cand_by_data[a])
            else:
                unres.append('NO_DESCRIPTOR')
            return
        v.descriptors = sorted(d.addr for d in descs)
        v.calls = sorted(c.call for d in descs for c in self.desc_calls[d.addr])
        v.routines = sorted({r for d in descs for r in self.routine_of(d.addr)})
        shapes = {(d.kind, d.nx, d.ny, d.x_axis, d.y_axis, self.cell_type(d.addr)) for d in descs}
        if len(shapes) > 1:
            bad.append('DESC_CONFLICT')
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
            if (ax, ay) != (d.x_axis, d.y_axis):
                bad.append('AXIS_ADDR')
        else:
            if sy != d.nx or sx not in (None, 1):
                bad.append('DIMS')
            if (ay or ax) != d.x_axis:
                bad.append('AXIS_ADDR')
        if ct and st != ct:
            bad.append('CELL_TYPE')
        w = WIDTH.get(ct or st, 1)
        lo, hi = d.data, d.data + d.nx * d.ny * w
        v.data_extent = (lo, hi)
        axes = self.axes(d)
        if any(t is None for _, _, t in axes):
            bad.append('DESC_CONFLICT')
            axes = [(p, n, t or 'uint8') for p, n, t in axes]
        if not in_cal(lo, hi - lo) or not all(in_cal(p, n * WIDTH[t]) for p, n, t in axes):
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

    def verdicts(self):
        return [self.verdict(r) for r in self.defs]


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
                    'call_sites', 'routines', 'cell_type_rom', 'data_lo', 'data_hi', 'decoders', 'rom_sha256',
                    'resolver'])
        for v in sorted(vs, key=lambda v: (v.storageaddress, v.name)):
            w.writerow([_h(v.storageaddress), v.name, v.type, v.storagetype, v.verdict, ';'.join(v.reasons),
                        ' '.join(map(_h, v.descriptors)), ' '.join(map(_h, v.calls)),
                        ' '.join(map(_h, v.routines)), v.cell_type_rom,
                        _h(v.data_extent[0]) if v.data_extent else '', _h(v.data_extent[1]) if v.data_extent else '',
                        DECODERS if v.verdict == 'VERIFIED' else '', res.rom.sha256, VERSION])
    with open(os.path.join(outdir, 's0_descriptors.csv'), 'w', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['descriptor', 'kind', 'nx', 'ny', 'x_axis', 'y_axis', 'data', 'routines', 'cell_type'])
        for a in sorted(res.desc):
            d = res.desc[a]
            w.writerow([_h(a), d.kind, d.nx, d.ny if d.kind == '3D' else '', _h(d.x_axis), _h(d.y_axis),
                        _h(d.data), ' '.join(map(_h, res.routine_of(a))), res.cell_type(a) or ''])
    with open(os.path.join(outdir, 's0_references.csv'), 'w', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['call_site', 'routine', 'descriptor', 'r4_site', 'how', 'in_delay_slot', 'abi_assumed',
                    'provenance'])
        for a in sorted(res.desc_calls):
            for c in sorted(res.desc_calls[a], key=lambda c: c.call):
                w.writerow([_h(c.call), _h(c.routine), _h(a), _h(c.r4_site), c.how, int(c.in_slot), int(c.abi),
                            'direct'])
    return vs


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
