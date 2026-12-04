#!/usr/bin/env python3
"""S0 milestone M5: cross-check the resolver's decode against Ghidra SLEIGH (S0_DESCRIPTOR_RESOLVER.md section 8).

Steps (repo root, devbox):
  python3 Findings/LF79103P/tools/s0_crosscheck.py ranges build/s0_xcheck_ranges.txt
      every instruction a VERIFIED verdict depends on (Resolver.evidence_sites) plus the bodies of the
      hand-reviewed lookup routines, merged into start-end ranges (all starts are decoded instruction boundaries)
  devbox run -- Findings/LF79103P/emu/run_headless.sh script LF79Listing.java <abs>/build/s0_xcheck.tsv $(cat ...)
      Ghidra SLEIGH linear decode of those ranges (the harness's script, used unchanged)
  python3 Findings/LF79103P/tools/s0_crosscheck.py compare build/s0_xcheck.tsv
      compares, per instruction, the facts the resolver uses (length; constant value or literal address; call or
      branch kind and target; memory access width and base register) and writes data/s0_crosscheck.csv
Ghidra vs Capstone on the same ranges: tools/cross_decode.py build/s0_xcheck.tsv <ranges> (the harness's tool).
Read-only against the ROM.
"""
import bisect, csv, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import s0_resolver as s0  # noqa: E402
from s0_routines import ROUTINES as HAND  # noqa: E402

OUT_CSV = os.path.join(s0.FINDINGS, 'data', 's0_crosscheck.csv')
OUT_ROUTINES = os.path.join(s0.FINDINGS, 'data', 's0_crosscheck_routines.csv')


def routine_body(code, entry, limit=0x400):
    """Decoded instructions of a routine: from its entry up to the next function entry (recursive-descent set)."""
    ent = sorted(code._entries)
    i = bisect.bisect_right(ent, entry)
    end = min(ent[i] if i < len(ent) else entry + limit, entry + limit)
    return [a for a in code.order if entry <= a < end]


def evidence(res):
    """addr -> set of reasons (table addresses / routine entries) for every instruction to check."""
    code = res.code
    code._preds()
    need = {}
    used = set(HAND)
    for v in res.verdicts():
        if v.verdict != 'VERIFIED':
            continue
        used |= set(v.routines)
        for a in res.evidence_sites(v):
            need.setdefault(a, set()).add('t%#x' % v.storageaddress)
    for r in used:
        for a in routine_body(code, r):
            need.setdefault(a, set()).add('r%#x' % r)
    return need


def routine_ranges(res):
    """start-end ranges of the bodies of every routine a VERIFIED verdict uses (for cross_decode.py)."""
    used = set()
    for v in res.verdicts():
        if v.verdict == 'VERIFIED':
            used |= set(v.routines)
    addrs = {a for r in used for a in routine_body(res.code, r)}   # decoded instructions only: no literal pools
    return [tuple(x) for x in ranges(res, addrs)]


def ranges(res, need):
    out = []
    for a in sorted(need):
        e = a + res.code.insns[a].size
        if out and out[-1][1] == a:
            out[-1][1] = e
        else:
            out.append([a, e])
    return out


# ---------------------------------------------------------------- comparison

def ghidra_rows(path):
    rows = {}
    with open(path) as f:
        for line in f:
            p = line.rstrip('\n').split('\t')
            if len(p) >= 4:
                rows[int(p[0], 16)] = (int(p[1]), p[2], p[3])
    return rows


NUM = re.compile(r'(-?0x[0-9a-f]+|-?\d+)')


def nums(text):
    return [int(x, 0) for x in NUM.findall(text.split(' ', 1)[1] if ' ' in text else '')]


def facts_agree(ins, g):
    """(ok, detail): do Ghidra's length and the fact the resolver uses agree for this instruction?"""
    glen, gm, gt = g
    if glen != ins.size:
        return False, 'length %d vs ghidra %d' % (ins.size, glen)
    k = ins.kind
    vals = [v & 0xFFFFFFFF for v in nums(gt)]
    if k == 'const':
        if gm not in ('movi20', 'movi20s', 'mov', 'mov.l', 'mov.w'):
            return False, 'const vs ghidra %s' % gm
        want = {ins.value & 0xFFFFFFFF}
        if ins.lit is not None:
            want.add(ins.lit)
        if gm == 'movi20s':
            want.add((ins.value >> 8) & 0xFFFFFFFF)
        return (bool(want & set(vals)), 'value %#x vs ghidra %s' % (ins.value, gt))
    if k == 'call':
        if ins.target is not None:                      # BSR disp
            return (gm == 'bsr' and ins.target in vals, 'bsr %#x vs ghidra %s' % (ins.target, gt))
        if ins.reg is not None:                         # JSR @Rn (delay slot) / JSR/N @Rn (none)
            want = 'jsr' if ins.slot else 'jsr/n'
            return (gm == want and re.search(r'@r%d\b' % ins.reg, gt) is not None,
                    '%s @r%d vs ghidra %s' % (want, ins.reg, gt))
        return (gm == 'bsrf', 'bsrf vs ghidra %s' % gt)
    if k == 'xfer':
        if ins.target is not None:                      # BRA / BT / BF / BT/S / BF/S
            if ins.text.startswith('bcc'):
                ok = gm in (('bt/s', 'bf/s') if ins.slot else ('bt', 'bf'))
            else:
                ok = gm == 'bra'
            return (ok and ins.target in vals, '%s %#x vs ghidra %s' % (ins.text, ins.target, gt))
        want = {'rts': ('rts', 'rte'), 'rts/n': ('rts/n', 'rtv/n'), 'jmp': ('jmp',), 'braf': ('braf',)}.get(ins.text, ())
        return (gm in want, '%s vs ghidra %s' % (ins.text, gt))
    if k == 'add':
        return (gm == 'add' and ins.imm in nums(gt), 'add #%d vs ghidra %s' % (ins.imm, gt))
    if k == 'mov':
        return (gm == 'mov' and 'r%d' % ins.src in gt and 'r%d' % ins.dst in gt, 'mov vs ghidra %s' % gt)
    if ins.mem is not None or ins.st is not None:
        width = (ins.mem or ins.st)[2]
        base = (ins.mem or ins.st)[0]
        suffix = {1: '.b', 2: '.w', 4: '.l'}[width]
        if ins.mem is not None and ins.mem[3] == 'bit':
            ok = gm.endswith('.b')
        elif ins.mem is not None and ins.mem[3].startswith('fld'):
            ok = gm.startswith('fmov')
        else:
            ok = gm.endswith(suffix)
        breg = 'gbr' if base == 16 else 'r%d' % base
        ok = ok and re.search(r'\b%s\b' % breg, gt) is not None
        return ok, '%s%s via %s vs ghidra %s' % ('ld' if ins.mem else 'st', suffix, breg, gt)
    return True, ''


def compare(res, need, tsv):
    g = ghidra_rows(tsv)
    rows, bad = [], {}
    for a in sorted(need):
        ins = res.code.insns[a]
        if a not in g:
            ok, why = False, 'not decoded by ghidra'
        else:
            ok, why = facts_agree(ins, g[a])
        rows.append(['%#x' % a, ins.text or ins.kind, g[a][2] if a in g else '', int(ok), '' if ok else why,
                     ' '.join(sorted(need[a]))])
        if not ok:
            bad[a] = why
    with open(OUT_CSV, 'w', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['addr', 'own', 'ghidra', 'agree', 'detail', 'used_by'])
        w.writerows(rows)
    return len(rows), bad


def compare_routines(res, tsv):
    """Ghidra vs Capstone (tools/cross_decode.py, the harness's tool) on each used routine body. Needs Capstone
    (devbox); returns the number of routines with mismatches, or None when Capstone is not available."""
    import subprocess
    try:
        import capstone  # noqa: F401
    except ImportError:
        print('capstone not available: routine bodies not cross-decoded (run under devbox)')
        return None
    used = set(HAND)
    for v in res.verdicts():
        if v.verdict == 'VERIFIED':
            used |= set(v.routines)
    rows, nbad = [], 0
    for r in sorted(used):
        rs = ranges(res, set(routine_body(res.code, r)))
        if not rs:
            continue
        p = subprocess.run([sys.executable, os.path.join(HERE, 'cross_decode.py'), tsv] +
                           ['%x-%x' % tuple(x) for x in rs], capture_output=True, text=True)
        m = re.search(r'compared=(\d+) mismatches=(\d+)', p.stdout)
        comp, mis = (int(m.group(1)), int(m.group(2))) if m else (0, -1)
        nbad += mis != 0
        rows.append(['%#x' % r, comp, mis, 'hand' if r in HAND else 'auto'])
    with open(OUT_ROUTINES, 'w', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['routine', 'instructions', 'ghidra_vs_capstone_mismatches', 'signature'])
        w.writerows(rows)
    return nbad


def main(argv):
    if len(argv) < 3 or argv[1] not in ('ranges', 'compare'):
        print(__doc__)
        return 2
    res = s0.Resolver()
    need = evidence(res)
    if argv[1] == 'ranges':
        rs = ranges(res, need)
        with open(argv[2], 'w') as f:
            f.write(' '.join('%x-%x' % (s, e) for s, e in rs) + '\n')
        print('%d instructions in %d ranges -> %s' % (len(need), len(rs), argv[2]))
        with open(argv[2] + '.routines', 'w') as f:
            f.write(' '.join('%x-%x' % se for se in routine_ranges(res)) + '\n')
        return 0
    n, bad = compare(res, need, argv[2])
    print('%d instructions compared, %d disagree -> %s' % (n, len(bad), os.path.relpath(OUT_CSV)))
    rbad = compare_routines(res, argv[2])
    if rbad is not None:
        print('routine bodies, Ghidra vs Capstone: %d routines with mismatches -> %s' % (
            rbad, os.path.relpath(OUT_ROUTINES)))
        bad = bad or ({0: 'routine mismatch'} if rbad else {})
    for a, why in sorted(bad.items())[:20]:
        print('  %#x %s' % (a, why))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
