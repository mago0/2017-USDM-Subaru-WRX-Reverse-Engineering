#!/usr/bin/env python3
"""S0 milestone M3: axis-input and output RAM endpoints of each direct lookup call (S0_DESCRIPTOR_RESOLVER.md).

For every call that S0 resolved directly (descriptor or implicit-axis), finds where the axis inputs (r5 = Y or the
only axis, r6 = X for 3D) come from and where the result (r0) is stored. Symbolic block dataflow over the own-decoder
sweep (s0_resolver.Code). Register values:
  ('c', v)            constant
  ('m', addr, w)      value read from RAM addr (width w; extensions keep it direct)
  ('k', addr, w)      value read from ROM (a calibration constant)
  ('d', leaves)       derived (arithmetic) from the leaves (RAM / ROM reads, parameters, call results)
  ('p', r)            parameter register r on entry to the containing function
  ('sp', off)         stack pointer value, off = bytes relative to SP on function entry
  ('a', off)          incoming stack argument (the slot at entry SP + off, off >= 0)
  ('s',)              stack content that could not be tracked
  ('r', call)         return value of a call
Stack slots are tracked as pseudo-registers ('S', off) through pushes, pops, MOVMU/MOVML, ADD #imm,R15 and
@(disp,R15) / frame-pointer accesses; stack arguments are resolved at each caller from its own stack map.
A parameter is resolved one or two levels up by evaluating the register at every caller of the containing function.
The output is followed forward on the fall-through path from the call (copies, extensions, arithmetic marked
derived) to stores through a constant base (RAM or GBR) or to the function's return (then into the callers).
Nothing is guessed: anything else is reported as 'unknown' / 'stack'. Read-only against the ROM.

Usage (repo root):  python3 Findings/LF79103P/tools/s0_endpoints.py [--out DIR]   writes s0_endpoints.csv
"""
import bisect, csv, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import s0_resolver as s0  # noqa: E402

RAM = (0xFFF80000, 0xFFFA0000)
DEPTH = 48
SHIFT1 = {0x00, 0x01, 0x04, 0x05, 0x20, 0x21, 0x24, 0x25, 0x08, 0x09, 0x18, 0x19, 0x28, 0x29,
          0x81, 0x85, 0x91, 0x95, 0x11, 0x15}   # shifts, rotates, clipu/clips, cmp/pz|pl (no write: harmless)


def leaves(v):
    if v is None:
        return {('?',)}
    t = v[0]
    if t == 'c':
        return set()
    if t == 'd':
        return set(v[1])
    if t in ('m', 'k'):
        return {(t, v[1])}
    return {v}


def derive(*vals):
    if any(v is not None and v[0] == 'sp' for v in vals):
        return None
    ls = set()
    for v in vals:
        ls |= leaves(v)
    if ('?',) in ls:
        return None
    if not ls:
        return None if any(v is None for v in vals) else ('d', frozenset())
    return ('d', frozenset(ls))


def mem_value(base, disp, width, regs=None):
    if base is None:
        return None
    if base[0] == 'sp':
        off = base[1] + disp
        v = regs.get(('S', off)) if regs is not None else None
        if v is not None:
            return v
        return ('a', off) if off >= 0 else ('s',)
    if base[0] == 's':
        return ('s',)
    if base[0] == 'c':
        a = (base[1] + disp) & 0xFFFFFFFF
        if RAM[0] <= a < RAM[1]:
            return ('m', a, width)
        if a < 0x200000:
            return ('k', a, width)
    return None


class Sym:
    def __init__(self, code):
        self.code = code
        code._preds()
        self.entries = code._entries
        self.ent_sorted = code._entries_sorted
        self.cache = {}

    # -------- instruction semantics
    def step(self, regs, ins, call_ret=None):
        k = ins.kind
        if k == 'const':
            regs[ins.dst] = ('c', ins.value)
        elif k == 'add':
            v = regs.get(ins.dst)
            if v and v[0] == 'c':
                regs[ins.dst] = ('c', (v[1] + ins.imm) & 0xFFFFFFFF)
            elif v and v[0] == 'sp':
                regs[ins.dst] = ('sp', v[1] + ins.imm)
            else:
                regs[ins.dst] = derive(v)
        elif k == 'mov':
            regs[ins.dst] = regs.get(ins.src)
        elif k == 'call':
            for r in range(8):
                regs[r] = None
            regs[17] = None
            regs[0] = ('r', ins.addr)
        elif k == 'clobber_all':
            regs.clear()
        elif k == 'opaque':
            self.opaque(regs, ins)

    def push(self, regs, width, value):
        sp = regs.get(15)
        if sp is None or sp[0] != 'sp':
            regs[15] = None
            return
        regs[15] = ('sp', sp[1] - width)
        regs[('S', sp[1] - width)] = value if width == 4 else None

    def pop(self, regs, width):
        sp = regs.get(15)
        if sp is None or sp[0] != 'sp':
            regs[15] = None
            return None
        v = regs.get(('S', sp[1]))
        regs[15] = ('sp', sp[1] + width)
        return v if v is not None else (('a', sp[1]) if sp[1] >= 0 else ('s',))

    def stack_op(self, regs, w):
        """Handle the R15 push/pop forms; return True if w was one."""
        hi, n, m, lo = w >> 12, (w >> 8) & 0xF, (w >> 4) & 0xF, w & 0xF
        if hi == 0x2 and n == 15 and lo in (0x4, 0x5, 0x6):           # MOV.x Rm,@-R15
            self.push(regs, 1 << (lo - 4), regs.get(m))
            return True
        if hi == 0x6 and m == 15 and lo in (0x4, 0x5, 0x6):           # MOV.x @R15+,Rn
            v = self.pop(regs, 1 << (lo - 4))
            if n != 15:
                regs[n] = v if lo == 0x6 else None
            return True
        if hi == 0x4 and (w & 0xFF) in (0xF0, 0xF1):                   # MOVMU.L / MOVML.L Rm,@-R15
            regs_saved = (list(range(n, 15)) + ['pr']) if (w & 0xFF) == 0xF0 else (
                list(range(0, 15)) + ['pr'] if n == 15 else list(range(0, n + 1)))   # register in bits 8-11
            for r in reversed(regs_saved):
                self.push(regs, 4, regs.get(r) if r != 'pr' else None)
            return True
        if hi == 0x4 and (w & 0xFF) in (0xF4, 0xF5):                   # MOVMU.L / MOVML.L @R15+,Rn
            restored = (list(range(n, 15)) + ['pr']) if (w & 0xFF) == 0xF4 else (
                list(range(0, 15)) + ['pr'] if n == 15 else list(range(0, n + 1)))
            for r in restored:
                v = self.pop(regs, 4)
                if r != 'pr':
                    regs[r] = v
            return True
        if hi == 0xF and n == 15 and lo == 0xB:                       # FMOV.S FRm,@-R15 (FPSCR.SZ = 0)
            self.push(regs, 4, None)
            return True
        if hi == 0xF and m == 15 and lo == 0x9:                       # FMOV.S @R15+,FRn
            self.pop(regs, 4)
            return True
        if hi == 0x4 and n == 15 and (w & 0xF) in (0x2, 0x3):          # STS.L / STC.L x,@-R15
            self.push(regs, 4, None)
            return True
        if hi == 0x4 and n == 15 and (w & 0xF) in (0x6, 0x7):          # LDS.L / LDC.L @R15+,x
            self.pop(regs, 4)
            if (w & 0xFF) == 0x17:
                regs[16] = None
            return True
        return False

    def opaque(self, regs, ins):
        w = ins.word
        if w is not None and ins.size == 2 and self.stack_op(regs, w):
            return
        if ins.gbr is not None:
            regs[16] = regs.get(ins.gbr[1]) if ins.gbr[0] == 'set' else None
            if ins.gbr[0] == 'lost':
                regs.pop(ins.gbr[1], None)
            return
        if ins.ld_dst is not None and ins.mem is not None:
            base, disp, width, op, _ = ins.mem
            b = regs.get(base)
            val = mem_value(b, disp, width, regs)
            if op.endswith('+') and b is not None and b[0] == 'c':
                regs[base] = ('c', b[1] + width)
            elif op.endswith('+'):
                regs.pop(base, None)
            regs[ins.ld_dst] = val
            return
        if ins.st is not None:
            b = regs.get(ins.st[0])
            if b is not None and b[0] == 'sp':
                regs[('S', b[1] + ins.st[1])] = regs.get(ins.st[3]) if ins.st[2] == 4 else None
        if w is None or ins.size == 4:
            for r in ins.clob or ():
                regs[r] = None
            return
        hi, n, m, lo = w >> 12, (w >> 8) & 0xF, (w >> 4) & 0xF, w & 0xF
        g = regs.get
        if hi == 0x0 and lo in (0xC, 0xD, 0xE):                 # MOV.x @(R0,Rm),Rn
            r0, b = g(0), g(m)
            regs[n] = mem_value(b, r0[1], 1 << (lo - 0xC), regs) if r0 and r0[0] == 'c' and isinstance(
                r0[1], int) else None
            return
        if hi == 0x0 and lo in (0x4, 0x5, 0x6):                  # MOV.x Rm,@(R0,Rn)
            r0, b = g(0), g(n)
            if r0 and r0[0] == 'c' and b is not None and b[0] == 'sp':
                regs[('S', b[1] + r0[1])] = g(m) if lo == 0x6 else None
            return
        if hi == 0x6:
            if lo in (0xC, 0xD, 0xE, 0xF):                       # extu/exts: keep the source
                regs[n] = g(m)
            elif lo in (0x7, 0x8, 0x9, 0xA, 0xB):                # not, swap, negc, neg
                regs[n] = derive(g(m))
            else:
                regs[n] = None
        elif hi == 0x3 and lo in (0x4, 0x8, 0xA, 0xB, 0xC, 0xE, 0xF):
            regs[n] = derive(g(n), g(m))
        elif hi == 0x3 and lo in (0x5, 0xD):
            regs[17] = derive(g(n), g(m))
        elif hi == 0x2 and lo in (0x9, 0xA, 0xB, 0xD):
            regs[n] = derive(g(n), g(m))
        elif hi == 0x2 and lo in (0xE, 0xF):
            regs[17] = derive(g(n), g(m))
        elif hi == 0x2 and lo in (0x4, 0x5, 0x6):                # MOV.x Rm,@-Rn (push): Rn moves, value kept
            pass
        elif hi == 0x2:
            pass
        elif hi == 0x0 and lo == 0x7:
            regs[17] = derive(g(n), g(m))
        elif hi == 0x0 and (w & 0xFF) == 0x1A:                   # STS MACL,Rn
            regs[n] = g(17)
        elif hi == 0x4 and (w & 0xFF) in SHIFT1:
            if (w & 0xFF) not in (0x11, 0x15):
                regs[n] = derive(g(n))
        elif hi == 0x4 and lo in (0xC, 0xD):                     # SHAD / SHLD Rm,Rn
            regs[n] = derive(g(n), g(m))
        elif hi == 0x4 and (w & 0xFF) in (0x80, 0x84, 0x94):     # MULR / DIVU / DIVS R0,Rn
            regs[n] = derive(g(0), g(n))
        elif hi == 0xC and (w >> 8) in (0xC9, 0xCA, 0xCB):        # AND/XOR/OR #imm,R0
            regs[0] = derive(g(0))
        elif hi == 0xC and (w >> 8) == 0xC7:                     # MOVA
            regs[0] = None
        elif hi in (0x1, 0x8, 0xC) or (hi == 0x2):
            pass
        else:
            for r in ins.clob or ():
                regs[r] = None

    # -------- block dataflow
    def simulate(self, start, end, regs):
        order, insns = self.code.order, self.code.insns
        k = start
        while k < end:
            ins = insns[order[k]]
            if ins.kind == 'call' and ins.slot and k + 1 < end:
                self.step(regs, insns[order[k + 1]])
                self.step(regs, ins)
                k += 2
                continue
            self.step(regs, ins)
            k += 1
        return regs

    def entry(self, j, depth=DEPTH):
        key = (j, depth)
        if key not in self.cache:
            self.cache[key] = self._entry(j, depth)
        return dict(self.cache[key])

    def _entry(self, j, depth):
        code = self.code
        a = code.order[j]
        if a in self.entries:
            return {r: ('p', r) for r in (4, 5, 6, 7)} | {15: ('sp', 0)}
        if depth <= 0 or j <= 0:
            return {}
        sources = []
        for bi in code._pred.get(a, []):
            s = code.block_start(bi)
            regs = self.simulate(s, bi, self.entry(s, depth - 1))
            b = code.insns[code.order[bi]]
            if b.slot and bi + 1 < len(code.order):
                self.step(regs, code.insns[code.order[bi + 1]])
            sources.append(regs)
        p = code.insns[code.order[j - 1]]
        pp = code.insns[code.order[j - 2]] if j >= 2 else None
        if pp is not None and pp.kind == 'xfer' and pp.slot:
            if pp.text.startswith('bcc'):
                s = code.block_start(j - 2)
                regs = self.simulate(s, j - 2, self.entry(s, depth - 1))
                self.step(regs, p)
                sources.append(regs)
        elif p.kind == 'xfer':
            if p.text.startswith('bcc'):
                s = code.block_start(j - 1)
                sources.append(self.simulate(s, j - 1, self.entry(s, depth - 1)))
        elif code.order[j - 1] + p.size == code.order[j]:
            s = code.block_start(j - 1)
            sources.append(self.simulate(s, j, self.entry(s, depth - 1)))
        if not sources:
            return {}
        out = dict(sources[0])
        for src in sources[1:]:
            for r in list(out):
                x, y = out[r], src.get(r)
                if x == y:
                    continue
                out[r] = derive(x, y) if x is not None and y is not None and x[0] not in ('c', 'sp') and \
                    y[0] not in ('c', 'sp') else None
        return out

    # -------- per-function fixpoint (no depth limit; used by the resolver's fallbacks)
    def _merge(self, a, b):
        out = {}
        for r in a.keys() & b.keys():
            x, y = a[r], b[r]
            if x == y:
                out[r] = x
            elif x is not None and y is not None and x[0] not in ('c', 'sp') and y[0] not in ('c', 'sp'):
                out[r] = derive(x, y)
        return out

    def function_fixpoint(self, entry, max_rounds=64):
        """In-states of every block of the function at `entry` (decoded instructions up to the next entry),
        iterated to a fixpoint. The entry block starts with the parameters; a block that can also be entered from
        outside the function starts empty. Returns {block start index: state} or {} when it does not settle."""
        if not hasattr(self, '_fix'):
            self._fix = {}
            self._fix_range = {}
            self._fix_blocks = {}
        if entry in self._fix:
            return self._fix[entry]
        code = self.code
        idx = getattr(self, '_idx', None) or {a: i for i, a in enumerate(code.order)}
        self._idx = idx
        entry = self.region_start(entry)
        if entry in self._fix:
            return self._fix[entry]
        k0, k1 = self.region_bounds(entry)
        if k0 is None:
            self._fix[entry] = {}
            return {}
        starts = {k0}
        for k in range(k0, k1):
            a = code.order[k]
            if a in code.targets:
                starts.add(k)
            x = code.insns[a]
            if k + 1 < k1 and code.order[k] + x.size != code.order[k + 1]:
                starts.add(k + 1)
            if x.kind == 'xfer':
                starts.add(k + (2 if x.slot else 1))
        starts = sorted(s for s in starts if k0 <= s < k1)
        self._fix_blocks[k0] = starts
        nxt = {s: (starts[j + 1] if j + 1 < len(starts) else k1) for j, s in enumerate(starts)}
        succ, outside = {}, set()
        for s in starts:
            e_ = nxt[s]
            last = e_ - 1
            x = code.insns[code.order[last]]
            br = code.insns[code.order[last - 1]] if last - 1 >= s else None
            term = x if x.kind == 'xfer' else (br if br is not None and br.kind == 'xfer' and br.slot else None)
            succ[s] = []
            if term is not None:
                t = idx.get(term.target) if term.target is not None else None
                if t is not None and t in nxt:
                    succ[s].append(t)
                if term.text.startswith('bcc') and e_ in nxt:
                    succ[s].append(e_)
            elif e_ in nxt and code.order[e_ - 1] + code.insns[code.order[e_ - 1]].size == code.order[e_]:
                succ[s].append(e_)
        for s in starts:          # entered from outside the function (another branch or entry)?
            a = code.order[s]
            if s != k0 and ((a in self.entries and (a in self.call_targets() or self.region_start(a) != entry))
                            or any(not (k0 <= b < k1) for b in code._pred.get(a, []))):
                outside.add(s)
        state = {s: None for s in starts}
        state[k0] = {r: ('p', r) for r in (4, 5, 6, 7)} | {15: ('sp', 0)}
        for s in outside:
            state[s] = {}
        work = [k0] + sorted(outside)
        rounds = 0
        while work and rounds < max_rounds * len(starts):
            rounds += 1
            s = work.pop(0)
            out = self.simulate(s, nxt[s], dict(state[s]))
            for t in succ[s]:
                new = dict(out) if state[t] is None else self._merge(state[t], out)
                if t in outside:
                    new = {}
                if new != state[t]:
                    state[t] = new
                    if t not in work:
                        work.append(t)
        if work:
            self._fix[entry] = {}
            return {}
        res = {s: v for s, v in state.items() if v is not None}
        self._fix[entry] = res
        self._fix_range[entry] = (k0, k1)
        return res

    def call_targets(self):
        if not hasattr(self, '_ctargets'):
            self._ctargets = {c.routine for c in self.code.calls() if c.routine is not None}
        return self._ctargets

    def region_start(self, entry):
        """Start of the function region containing a listed entry. Regions are assigned once, in address order: a
        listed entry that no call targets and that code of an earlier region branches into (within 0x1000 bytes)
        joins that region, together with every listed entry in between, provided none of those is a call target
        (a called function in between would make the merge invalid). functions.csv comes from an upstream pass and
        lists some labels inside functions as entries (data/s0_false_entries.csv)."""
        if not hasattr(self, '_regions'):
            self._assign_regions()
        return self._regions.get(entry, entry)

    def _assign_regions(self):
        """Region of every listed entry, in address order. A listed entry that no call targets joins an earlier
        function F when code of F (within 0x1000 bytes before it) branches into its range:
          - strictly inside the range: the entry is a label inside F, and so is every uncalled listed entry in
            between (compiled functions are contiguous): kinds 'branch-into-body' and 'inside-body';
          - only to the entry itself (could be a tail call): it joins only if every listed entry in between has
            already joined F: kind 'branch-to-entry-only'.
        A called entry in between stops the merge. Everything else stays its own region."""
        code = self.code
        code._preds()
        idx = getattr(self, '_idx', None) or {a: i for i, a in enumerate(code.order)}
        self._idx = idx
        ents, calls = self.ent_sorted, self.call_targets()
        reg, why = {}, {}
        for j, cur in enumerate(ents):
            reg.setdefault(cur, cur)
            k = idx.get(cur)
            if cur in calls or k is None or reg[cur] != cur:
                continue
            nxt = ents[j + 1] if j + 1 < len(ents) else 0x1F0000
            src, kk = [], k
            while kk < len(code.order) and code.order[kk] < nxt:
                src += [(code.order[kk], code.order[b]) for b in code._pred.get(code.order[kk], [])
                        if cur - 0x1000 <= code.order[b] < cur]
                kk += 1
            if not src:
                continue
            back = ents[bisect.bisect_right(ents, min(b for _, b in src)) - 1]
            span = ents[bisect.bisect_left(ents, back) + 1:j]
            if any(x in calls for x in span):
                continue
            r = reg[back]
            if r not in calls:
                continue                         # the containing function must be a real (called) function
            if any(a != cur for a, _ in src):
                for x in span:
                    if reg[x] != r:
                        reg[x], why[x] = r, 'inside-body'
                reg[cur], why[cur] = r, 'branch-into-body'
            elif all(reg[x] == r for x in span):
                reg[cur], why[cur] = r, 'branch-to-entry-only'
        self._regions, self._region_why = reg, why

    def region_bounds(self, entry):
        """(k0, k1) order indexes of the region that starts at `entry` (entry must be a region start)."""
        code = self.code
        idx = self._idx
        j = bisect.bisect_right(self.ent_sorted, entry)
        while j < len(self.ent_sorted) and self.region_start(self.ent_sorted[j]) == entry:
            j += 1
        end = self.ent_sorted[j] if j < len(self.ent_sorted) else 0x1F0000
        k0 = idx.get(entry)
        k1 = k0
        while k1 is not None and k1 < len(code.order) and code.order[k1] < end:
            k1 += 1
        return k0, k1

    def _block_of(self, i, k0, k1):
        """Start index of the fixpoint block containing order index i."""
        return max((b for b in self._fix_blocks.get(k0, ()) if b <= i), default=None)

    def fix_state_before(self, i):
        """Fixpoint state just before order[i] (None if the function's fixpoint is unavailable)."""
        code = self.code
        fn = self.function_of(code.order[i])
        st = self.function_fixpoint(fn)
        if not st:
            return None
        k0, k1 = self._fix_range.get(self.region_start(fn), (None, None))
        if k0 is None or not (k0 <= i < k1):
            return None                          # the instruction is outside the region the fixpoint covers
        s = max((b for b in st if b <= i), default=None)
        if s is None or self._block_of(i, k0, k1) != s:
            return None                          # the block holding i has no fixpoint state (unreached)
        return self.simulate(s, i, dict(st[s]))

    def state_at_call(self, i):
        """Registers at the call instruction order[i], after its delay slot."""
        code = self.code
        s = code.block_start(i)
        regs = self.simulate(s, i, self.entry(s))
        ins = code.insns[code.order[i]]
        if ins.slot and i + 1 < len(code.order):
            self.step(regs, code.insns[code.order[i + 1]])
        return regs

    def function_of(self, addr):
        i = bisect.bisect_right(self.ent_sorted, addr) - 1
        return self.ent_sorted[i] if i >= 0 else None


def fmt(v):
    if v is None:
        return 'unknown'
    t = v[0]
    if t == 'c':
        return 'const:%#x' % v[1] if isinstance(v[1], int) else 'const'
    if t == 'm':
        return 'ram:%#x/%d' % (v[1], v[2])
    if t == 'k':
        return 'rom:%#x/%d' % (v[1], v[2])
    if t == 's':
        return 'stack'
    if t == 'sp':
        return 'stackptr'
    if t == 'a':
        return 'stackarg:+%d' % v[1]
    if t == 'r':
        return 'ret:%#x' % v[1]
    if t == 'p':
        return 'param:r%d' % v[1]
    if t == 'd':
        ls = sorted(fmt_leaf(x) for x in v[1])
        return 'derived(' + ' '.join(ls) + ')' if ls else 'derived'
    return 'unknown'


def fmt_leaf(x):
    if x[0] in ('m', 'k'):
        return ('ram:%#x' if x[0] == 'm' else 'rom:%#x') % x[1]
    return fmt(x)


class Endpoints:
    def __init__(self, res):
        self.res = res
        self.code = res.code
        self.sym = Sym(self.code)
        self.idx = {a: i for i, a in enumerate(self.code.order)}
        self.callers = {}
        for c in self.code.calls():
            if c.routine is not None:
                self.callers.setdefault(c.routine, []).append(c.call)

    def value(self, call, reg, depth=2):
        """Formatted sources of register reg at the call (after the slot); params resolved through callers."""
        i = self.idx[call]
        v = self.sym.state_at_call(i).get(reg)
        return self._resolve(call, v, depth)

    def _resolve(self, call, v, depth):
        ls = leaves(v) if v is not None and v[0] in ('p', 'a', 'd') else None
        params = sorted(x for x in ls if x[0] in ('p', 'a')) if ls else []
        if not params or depth <= 0:
            return [fmt(v)]
        fn = self.sym.function_of(call)
        sites = self.callers.get(fn, [])
        if not sites:
            return [fmt(v) + ' (no resolved caller of %#x)' % fn]
        out = []
        for site in sorted(sites):
            for p in params:
                for x in self.arg_at(site, p, depth - 1):
                    out.append('%s%s via %#x' % ('' if v[0] in ('p', 'a') else 'derived from ', x, site))
        return sorted(set(out))

    def raw_arg(self, site, p):
        """Symbolic value of parameter p (('p', r) or ('a', off)) at the caller's call site."""
        st = self.sym.state_at_call(self.idx[site])
        if p[0] == 'p':
            return st.get(p[1])
        sp = st.get(15)
        if sp is None or sp[0] != 'sp':
            return None
        return mem_value(sp, p[1], 4, st)

    def arg_at(self, site, p, depth):
        return self._resolve(site, self.raw_arg(site, p), depth)

    def output(self, call, depth=1, limit=40):
        """Where r0 after the call goes: stores through a constant base, or the function return."""
        order, insns = self.code.order, self.code.insns
        i = self.idx[call]
        regs = self.sym.state_at_call(i)
        regs = {r: v for r, v in regs.items()}
        track = {0: 'direct'}
        out = set()
        k = i + (2 if insns[order[i]].slot else 1)
        stop = None
        while k < len(order) and k - i <= limit and track:
            x = insns[order[k]]
            if x.st is not None and x.st[3] in track:
                base = 16 if x.st[0] == 16 else x.st[0]
                b = regs.get(base)
                tag = '' if track[x.st[3]] == 'direct' else ' (derived)'
                if b is not None and b[0] == 'sp':
                    out.add('stack')
                elif b is not None and b[0] == 'c' and RAM[0] <= (b[1] + x.st[1]) & 0xFFFFFFFF < RAM[1]:
                    out.add('ram:%#x/%d%s' % ((b[1] + x.st[1]) & 0xFFFFFFFF, x.st[2], tag))
                elif b is not None and b[0] in ('p', 'a'):
                    out |= self.pointer_targets(call, b, x.st[1], x.st[2], tag)
                else:
                    out.add('store-base-unknown')
            before = dict(regs)
            if x.kind == 'mov':
                if x.src in track:
                    track[x.dst] = track[x.src]
                else:
                    track.pop(x.dst, None)
            elif x.kind == 'call':
                for r in range(8):
                    track.pop(r, None)
            elif x.kind in ('const', 'add'):
                if x.kind == 'const':
                    track.pop(x.dst, None)
            elif x.kind == 'opaque' and x.word is not None and x.size == 2:
                w = x.word
                hi, n, m, lo = w >> 12, (w >> 8) & 0xF, (w >> 4) & 0xF, w & 0xF
                if hi == 0x6 and lo in (0xC, 0xD, 0xE, 0xF) and m in track:
                    track[n] = track[m]
                elif hi == 0x6 and m in track and lo in (0x7, 0x8, 0x9, 0xA, 0xB):
                    track[n] = 'derived'
                elif hi in (0x2, 0x3) and m in track and x.clob == {n} and not (hi == 0x2 and lo in (0xE, 0xF)):
                    track[n] = 'derived'
                elif hi == 0x4 and n in track and (w & 0xFF) in SHIFT1 | {0x80, 0x84, 0x94}:
                    track[n] = 'derived'
                elif (hi == 0x2 and lo in (0xE, 0xF) or hi == 0x3 and lo in (0x5, 0xD) or hi == 0x0 and lo == 0x7) \
                        and (n in track or m in track):
                    track[17] = 'derived'                             # MACL
                elif hi == 0x0 and (w & 0xFF) == 0x1A and 17 in track:
                    track[n] = 'derived'                              # STS MACL,Rn
                elif hi == 0x0 and lo in (0x4, 0x5, 0x6) and m in track:
                    b, r0 = regs.get(n), regs.get(0)
                    if b is not None and b[0] == 'c' and r0 is not None and r0[0] == 'c':
                        out.add('ram:%#x/%d (indexed)' % ((b[1] + r0[1]) & 0xFFFFFFFF, 1 << (lo - 4)))
                    else:
                        out.add('indexed-store')
                else:
                    for r in x.clob or ():
                        if not (hi in (0x2, 0x3) and r == n and n in track):
                            track.pop(r, None)
            elif x.kind == 'opaque':
                for r in x.clob or ():
                    track.pop(r, None)
            elif x.kind == 'clobber_all':
                track.clear()
            self.sym.step(regs, x)
            if x.kind == 'xfer':
                if x.text == 'rts' or x.text == 'rts/n':
                    rslot = insns[order[k + 1]] if x.slot else None
                    t2 = dict(track)
                    if rslot is not None and rslot.kind == 'mov':
                        if rslot.src in t2:
                            t2[rslot.dst] = t2[rslot.src]
                        else:
                            t2.pop(rslot.dst, None)
                    if 0 in t2:
                        if depth > 0:
                            fn = self.sym.function_of(call)
                            for site in sorted(self.callers.get(fn, [])):
                                for o in self.output(site, depth - 1):
                                    out.add('%s via return to %#x' % (o, site))
                        else:
                            out.add('return')
                    break
                if not x.text.startswith('bcc'):
                    if x.slot:
                        nx = insns[order[k + 1]]
                        if nx.st is not None and nx.st[3] in track:
                            b = regs.get(nx.st[0])
                            if b is not None and b[0] == 'c':
                                out.add('ram:%#x/%d' % ((b[1] + nx.st[1]) & 0xFFFFFFFF, nx.st[2]))
                        # follow an unconditional BRA once (common join after the lookup)
                    if x.target is not None and x.target in self.idx and stop is None:
                        stop = True
                        k = self.idx[x.target]
                        if x.slot:
                            self._slot_track(insns[order[self.idx[x.addr] + 1]], track)
                        continue
                    break
            k += 1
        return sorted(out) or ['unknown']

    def pointer_targets(self, call, ptr, disp, width, tag):
        """Store through a pointer parameter / stack argument: resolve the pointer at each caller."""
        fn = self.sym.function_of(call)
        out = set()
        for site in sorted(self.callers.get(fn, [])):
            v = self.raw_arg(site, ptr)
            if v is not None and v[0] == 'c' and RAM[0] <= (v[1] + disp) & 0xFFFFFFFF < RAM[1]:
                out.add('ram:%#x/%d%s via %#x' % ((v[1] + disp) & 0xFFFFFFFF, width, tag, site))
            else:
                out.add('pointer-%s via %#x' % (fmt(v), site))
        return out or {'pointer-arg (no resolved caller)'}

    @staticmethod
    def _slot_track(ins, track):
        if ins.kind == 'mov':
            if ins.src in track:
                track[ins.dst] = track[ins.src]
            else:
                track.pop(ins.dst, None)


def main(argv):
    out = argv[argv.index('--out') + 1] if '--out' in argv else os.path.join(s0.FINDINGS, 'data')
    n = write(s0.Resolver(), out)
    print('%d direct call sites -> %s' % (n, os.path.relpath(os.path.join(out, 's0_endpoints.csv'))))
    return 0


def write(res, out):
    ep = Endpoints(res)
    names = {}
    for r in res.defs:
        names.setdefault(int(r['storageaddress'], 16), []).append(r['name'])
    rows = []
    for d_addr, calls in sorted(res.desc_calls.items()):
        d = res.desc[d_addr]
        for c in calls:
            if c.provenance != 'direct':
                continue
            y = ep.value(c.call, 5) if d.kind == '3D' else []
            x = ep.value(c.call, 6 if d.kind == '3D' else 5)
            rows.append([c.call, c.routine, d_addr, d.data, d.kind, y, x, ep.output(c.call)])
    for data, calls in sorted(res.implicit.items()):
        for c in calls:
            if c.provenance != 'direct':
                continue
            rows.append([c.call, c.routine, None, data, '2D', [], ep.value(c.call, 5), ep.output(c.call)])
    path = os.path.join(out, 's0_endpoints.csv')
    with open(path, 'w', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['call_site', 'routine', 'descriptor', 'data', 'kind', 'y_input', 'x_input', 'output', 'tables'])
        for call, rt, da, data, kind, y, x, o in sorted(rows, key=lambda r: (r[3], r[0])):
            w.writerow(['%#x' % call, '%#x' % rt, '%#x' % da if da is not None else '', '%#x' % data, kind,
                        ' | '.join(y), ' | '.join(x), ' | '.join(o), ' / '.join(names.get(data, []))])
    return len(rows)


if __name__ == '__main__':
    sys.exit(main(sys.argv))
