#!/usr/bin/env python3
"""List data/functions.csv entries that the S0 analysis treats as false entries: labels inside a larger function.

Rule (s0_endpoints.Sym.region_start / _assign_regions): a listed entry that no resolved call targets joins the
earlier function on branch evidence (kinds below).
kind: 'branch-into-body' = earlier code of the containing function branches strictly inside the listed range (a label
inside the function); 'inside-body' = an uncalled listed entry between the containing function and such a label
(inside the body, since compiled functions are contiguous: usually a data island or a label); 'branch-to-entry-only'
= earlier code branches only to the entry itself (could also be a tail call into a real function: review before
deleting). For the S0 dataflow both are sound to merge (the branch carries the caller's
registers either way).

Usage (repo root):  python3 Findings/LF79103P/tools/s0_false_entries.py [--out CSV]
Writes data/s0_false_entries.csv for the harness thread (owner of functions.csv). Read-only against the ROM.
"""
import bisect, csv, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import s0_resolver as s0  # noqa: E402
from s0_endpoints import Sym  # noqa: E402

OUT = os.path.join(s0.FINDINGS, 'data', 's0_false_entries.csv')


def false_entries(code):
    sym = Sym(code)
    code._preds()
    idx = {a: i for i, a in enumerate(code.order)}
    ents = sym.ent_sorted
    listed = {int(r['address'], 16): r['ref_count'] for r in csv.DictReader(open(s0.FUNCTIONS))}
    rows = []
    for e in ents:
        if e not in listed:
            continue                       # entries added by S0 (resolved call targets), not in functions.csv
        r = sym.region_start(e)
        if r == e:
            continue
        j = bisect.bisect_right(ents, e)
        nxt = ents[j] if j < len(ents) else 0x1F0000
        k = idx.get(e)
        body = [code.order[x] for x in range(k, len(code.order)) if code.order[x] < nxt] if k is not None else []
        src = sorted({code.order[b] for a in body for b in code._pred.get(a, []) if e - 0x1000 <= code.order[b] < e})
        kind = sym._region_why.get(e, '')
        first = code.insns.get(e)
        rows.append([e, r, listed[e], kind, src, first.text if first is not None else 'not decoded (inside another '
                     'instruction or unreachable)'])
    return rows


def main(argv):
    out = argv[argv.index('--out') + 1] if '--out' in argv else OUT
    code = s0.Code(s0.Rom.load())
    rows = false_entries(code)
    with open(out, 'w', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['entry', 'containing_function', 'ref_count', 'kind', 'branches_in_from', 'first_instruction'])
        for e, r, rc, kind, src, first in rows:
            w.writerow(['%#x' % e, '%#x' % r, rc, kind, ' '.join('%#x' % x for x in src[:8]), first])
    print('%d false entries -> %s' % (len(rows), os.path.relpath(out)))
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv))
