#!/usr/bin/env python3
"""Find function starts missing from data/functions.csv (Capstone side; Ghidra agreement via LF79Flow.java).

Usage (repo root, under devbox):
  find_missing_functions.py flow   <seeds.txt> <out.csv>           Capstone bodies, same format as LF79Flow.java
  find_missing_functions.py cands  <functions.csv> <gh_cat.csv> <cands.csv>
  find_missing_functions.py check  <functions.csv> <gh_cat.csv> <cands.csv> <gh_cand.csv> <accepted.csv>
  find_missing_functions.py pointed <functions.csv> <addr,...> <cands.csv> [pointer|task_table]

Bodies: recursive descent from a seed, following fall-through and static branch targets (delay slots
included), not following calls, stopping at returns and computed jumps; outside 0x10000-0x6FFFF (calibration).

Candidate kinds (the referencing code must lie on a catalogued body in BOTH decoders):
  bsr        target of a bsr
  jsr_lit    target of jsr/jsr/n/jmp @Rn whose Rn was loaded by mov.l @(disp,pc),Rn a few instructions before
  thunk      target of movi20s/movi20 [+ add #imm,Rn] ... jmp/jsr @Rn
  prologue   first non-padding word (0x0009 / 0x0000) after a catalogued body's return / unconditional jump,
             not on any catalogued body, starting with a push (movmu.l, sts.l pr, mov.l Rm,@-r15, stc.l gbr)
  pointer    (pointed mode, for named addresses) a push prologue referenced by a 32-bit ROM pointer word, preceded
             by a return / unconditional jump and then only padding or literal-pool words (words loaded by a
             mov.w / mov.l @(disp,PC) in the preceding 1 KiB)
  task_table (pointed mode, kind task_table) the entry field of an OS task record (16-byte records at 0x1F5B80:
             entry, flags 0x01000000, priority, RAM pointer); no push prologue needed (frameless task bodies)
Acceptance (check): Capstone and Ghidra bodies from the candidate are identical (same instruction addresses and
lengths), no undecodable word on the flow, at least one return / jump end, no overlap with a catalogued body
except at whole-instruction boundaries, and no word of the body is a literal loaded by catalogued code.
Read-only against the ROM.
"""
import csv, os, re, struct, sys, collections
import capstone

rom = open(os.environ.get('ROM', '2017_WRX_FA20DIT_6MTread_image.bin'), 'rb').read()
md = capstone.Cs(capstone.CS_ARCH_SH, capstone.CS_MODE_BIG_ENDIAN | capstone.CS_MODE_SH2A | capstone.CS_MODE_SHFPU)
w = lambda a: struct.unpack('>H', rom[a:a + 2])[0]
u = lambda a: struct.unpack('>I', rom[a:a + 4])[0]
_dc = {}


def dec(a):
    if a not in _dc:
        _dc[a] = next(md.disasm(rom[a:a + 4], a), None)
    return _dc[a]


def code_addr(a):
    return 0 <= a < 0x200000 and not (0x10000 <= a < 0x70000) and a % 2 == 0


def succ(a):
    """(size, successors, delayed, end) for the instruction at a, or None if undecodable."""
    i = dec(a)
    if i is None:
        return None
    x = w(a); n = a + i.size; h = x >> 12; lo = x & 0xF0FF
    if h == 0xA:
        d = x & 0xFFF; d -= 0x1000 if d & 0x800 else 0
        return i.size, [a + 4 + 2 * d], True, True
    if (x & 0xFF00) in (0x8900, 0x8B00):
        d = x & 0xFF; d -= 0x100 if d & 0x80 else 0
        return i.size, [n, a + 4 + 2 * d], False, False
    if (x & 0xFF00) in (0x8D00, 0x8F00):
        d = x & 0xFF; d -= 0x100 if d & 0x80 else 0
        return i.size, [a + 4, a + 4 + 2 * d], True, False
    if x in (0x000B, 0x002B) or lo in (0x402B, 0x0023):      # rts, rte, jmp, braf
        return i.size, [], True, True
    if x == 0x006B or lo == 0x007B:                         # rts/n, rtv/n
        return i.size, [], False, True
    if h == 0xB or lo in (0x400B, 0x0003):                  # bsr, jsr, bsrf
        return i.size, [a + 4], True, False
    return i.size, [n], False, False


def body(s, limit=20000):
    seen = {}; bad = set(); ends = 0; work = [s]
    while work and len(seen) < limit:
        a = work.pop()
        if a in seen or not code_addr(a):
            continue
        r = succ(a)
        if r is None:
            bad.add(a); continue
        size, nxt, delayed, end = r
        seen[a] = size
        ends += end
        if delayed:
            sl = a + 2
            if dec(sl) is None: bad.add(sl)
            else: seen.setdefault(sl, dec(sl).size)
        work.extend(nxt)
    return seen, bad, ends


def read_seeds(p):
    return [int(r[0], 16) for r in csv.reader(open(p)) if r and r[0].startswith('0x')]


def read_flow(p):
    """seed -> ({addr: len}, {bad})"""
    out = collections.defaultdict(lambda: ({}, set()))
    for r in csv.reader(open(p)):
        if len(r) < 3: continue
        s = int(r[0], 16)
        if r[1] == 'BAD': out[s][1].add(int(r[2], 16))
        else: out[s][0][int(r[1], 16)] = int(r[2])
    return out


def literals(instrs):
    lit = set()
    for a in instrs:
        x = w(a)
        if x >> 12 == 0x9: lit |= {a + 4 + 2 * (x & 0xFF)}
        elif x >> 12 == 0xD:
            t = (a & ~3) + 4 + 4 * (x & 0xFF); lit |= {t, t + 2}
    return lit


def dest_reg(a):
    i = dec(a)
    if i is None or not i.op_str: return None
    m = re.search(r',\s*(r\d+)$', i.op_str)
    return m.group(1) if m else None


def prev_in(instrs, a):
    for k in (2, 4):
        if instrs.get(a - k) == k: return a - k
    return None


def resolve_reg(instrs, a, reg, steps=8):
    """Value of reg at a from mov.l @(disp,pc) or movi20[s] [+ add #imm] earlier in straight-line code."""
    add = 0; p = a
    for _ in range(steps):
        p = prev_in(instrs, p)
        if p is None: return None, None
        x = w(p); i = dec(p)
        if dest_reg(p) != reg: continue
        if x >> 12 == 0xD:
            return u((p & ~3) + 4 + 4 * (x & 0xFF)) + add, 'jsr_lit'
        if i.mnemonic in ('movi20', 'movi20s'):
            v = int(i.op_str.split(',')[0].lstrip('#'), 0) & 0xFFFFFFFF
            return (v + add) & 0xFFFFFFFF, 'thunk'
        if x >> 12 == 0x7:
            d = x & 0xFF; add += d - 0x100 if d & 0x80 else d; continue
        return None, None
    return None, None


PUSH = lambda x: (x & 0xF0FF) == 0x40F0 or x in (0x4F22, 0x4F13) or (x & 0xFF0F) == 0x2F06


def catalog(fpath, ghp):
    seeds = read_seeds(fpath)
    gh = read_flow(ghp)
    cs_ins = {}; gh_ins = {}
    for s in seeds:
        b, _, _ = body(s); cs_ins.update(b)
        gh_ins.update(gh[s][0])
    agree = {a for a, n in cs_ins.items() if gh_ins.get(a) == n}
    return set(seeds), cs_ins, agree


def cands(fpath, ghp, outp):
    seeds, ins, agree = catalog(fpath, ghp)
    found = collections.defaultdict(list)
    for a in sorted(agree):
        x = w(a); lo = x & 0xF0FF
        if x >> 12 == 0xB:
            d = x & 0xFFF; d -= 0x1000 if d & 0x800 else 0
            found[a + 4 + 2 * d].append(('bsr', a))
        elif lo in (0x400B, 0x402B, 0x404B):
            t, kind = resolve_reg(ins, a, 'r%d' % ((x >> 8) & 0xF))
            if t is not None: found[t].append((kind, a))
    # prologue after padding
    for a in sorted(agree):
        r = succ(a)
        if r is None or not r[3]: continue
        e = a + r[0] + (2 if r[2] else 0)
        while code_addr(e) and w(e) in (0x0009, 0x0000) and e not in ins: e += 2
        if code_addr(e) and e not in ins and e not in seeds and PUSH(w(e)):
            found[e].append(('prologue', a))
    with open(outp, 'w', newline='') as f:
        wr = csv.writer(f, lineterminator='\n'); wr.writerow(['entry', 'kind', 'from'])
        for t in sorted(found):
            if t in seeds or not code_addr(t) or t in ins: continue
            ks = sorted({k for k, _ in found[t]})
            wr.writerow([f'0x{t:06x}', '+'.join(ks), ' '.join(f'{k}:0x{s:x}' for k, s in found[t])])


def check(fpath, ghp, candp, ghc, outp):
    seeds, ins, agree = catalog(fpath, ghp)
    lit = literals(agree)
    gh = read_flow(ghc)
    rows = list(csv.DictReader(open(candp)))
    why = collections.Counter(); acc = []
    for r in rows:
        c = int(r['entry'], 16)
        b, bad, ends = body(c); gb, gbad = gh[c]
        reason = None
        if b != gb: reason = 'decoders_differ'
        elif bad or gbad: reason = 'undecodable'
        elif not ends: reason = 'no_end'
        elif any(a in lit or a + 2 in lit and n == 4 for a, n in b.items()): reason = 'overlaps_literal'
        else:
            for a, n in b.items():
                for k in range(2, n, 2):
                    if a + k in ins: reason = 'mid_instruction_overlap'
                if a not in ins and (a - 2 in ins and ins[a - 2] == 4): reason = 'mid_instruction_overlap'
            if reason is None and r['kind'] in ('prologue', 'pointer', 'task_table') and any(a in ins for a in b):
                reason = 'prologue_runs_into_catalogued'
        why[reason or 'accepted'] += 1
        if reason is None:
            shared = sum(1 for a in b if a in ins)
            acc.append([r['entry'], r['kind'], r['from'], len(b), shared])
    with open(outp, 'w', newline='') as f:
        wr = csv.writer(f, lineterminator='\n')
        wr.writerow(['entry', 'kind', 'from', 'instructions', 'shared_with_catalogued'])
        wr.writerows(acc)
    print(dict(why))


def after_end(s):
    """True when s follows a return / unconditional jump through padding or literal-pool words only."""
    lits = set()
    for a in range(max(0, s - 0x400), s, 2):
        x = w(a)
        if x >> 12 == 0x9: lits.add(a + 4 + 2 * (x & 0xFF))
        elif x >> 12 == 0xD:
            t = (a & ~3) + 4 + 4 * (x & 0xFF); lits |= {t, t + 2}
    for q in (s - 4, s - 2):                       # end immediately before s (no padding)
        r = succ(q)
        if r and r[3] and q + r[0] + (2 if r[2] else 0) == s: return True
    p = s - 2
    while w(p) in (0x0009, 0x0000) or p in lits: p -= 2
    for q in (p - 2, p):
        r = succ(q)
        if r and r[3] and q + r[0] + (2 if r[2] else 0) == p + 2: return True
    return False


def pointed(fpath, addrs, outp, kind='pointer'):
    """kind 'pointer' requires a push prologue; kind 'task_table' (entry field of an OS task record) does not."""
    seeds = set(read_seeds(fpath))
    with open(outp, 'w', newline='') as f:
        wr = csv.writer(f, lineterminator='\n'); wr.writerow(['entry', 'kind', 'from'])
        for t in (int(x, 16) for x in addrs.split(',')):
            refs = [i for i in range(0, len(rom) - 3, 2) if u(i) == t]
            ok = t not in seeds and code_addr(t) and (PUSH(w(t)) or kind == 'task_table') and after_end(t) and refs
            print(f'0x{t:06x}', 'pointer at', ' '.join(f'0x{i:x}' for i in refs), 'candidate' if ok else 'REJECTED')
            if ok: wr.writerow([f'0x{t:06x}', kind, ' '.join(f'pointer:0x{i:x}' for i in refs)])


if __name__ == '__main__':
    m = sys.argv[1]
    if m == 'flow':
        with open(sys.argv[3], 'w') as f:
            for s in read_seeds(sys.argv[2]):
                b, bad, _ = body(s)
                for a in sorted(b): f.write(f'0x{s:x},0x{a:x},{b[a]},{dec(a).mnemonic}\n')
                for a in sorted(bad): f.write(f'0x{s:x},BAD,0x{a:x}\n')
    elif m == 'cands': cands(*sys.argv[2:5])
    elif m == 'check': check(*sys.argv[2:7])
    elif m == 'pointed': pointed(*sys.argv[2:6])
