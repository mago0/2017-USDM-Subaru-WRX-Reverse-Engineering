#!/usr/bin/env python3
"""S0 verdicts for the WS1 write pipeline (S0_DESCRIPTOR_RESOLVER.md section 6.5, "WS1 gate").

Implements the write_pipeline resolver contract (tools/write_pipeline/resolver.py): an object with `name` and
`verdict(entry) -> Verdict(status, detail, source)`, where entry is a write_pipeline.tablemap.TableEntry.

    from s0_gate import S0Gate
    pipeline.run(stock, edits, tmap, resolver=S0Gate(stock), policy='require-verified')

The verdicts come from data/s0_verdicts.csv (regenerate with `s0_resolver.py report`). The gate answers
UNRESOLVED (never VERIFIED) when:
  - the image hash differs from the hash the verdicts were computed on (they describe that image only);
  - the CSV was written by another resolver version;
  - the table is not in the CSV (name + address);
  - require_ghidra=True and the verdict's decoders do not include the Ghidra cross-check (M5). Use this for the
    Tier 1/2 tables of FLASH_DANGER_RANKING.md.
MISMATCH passes through as MISMATCH. Read-only.
"""
import csv, hashlib, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
VERDICTS_CSV = os.path.join(os.path.dirname(HERE), 'data', 's0_verdicts.csv')

try:
    from write_pipeline.resolver import Verdict  # the pipeline's own type when available
except ImportError:  # pragma: no cover - standalone use
    from collections import namedtuple
    Verdict = namedtuple('Verdict', 'status detail source')


class S0Gate:
    def __init__(self, image, verdicts_csv=VERDICTS_CSV, require_ghidra=False):
        """image: the stock image bytes the edits apply to (or a path to it)."""
        if isinstance(image, (str, os.PathLike)):
            with open(image, 'rb') as f:
                image = f.read()
        self.sha256 = hashlib.sha256(bytes(image)).hexdigest()
        self.require_ghidra = require_ghidra
        import s0_resolver
        self.version = s0_resolver.VERSION
        self.rows = {}
        with open(verdicts_csv, newline='') as f:
            for r in csv.DictReader(f):
                self.rows[(int(r['storageaddress'], 16), r['name'])] = r
        any_row = next(iter(self.rows.values()), {})
        self.csv_sha = any_row.get('rom_sha256', '')
        self.csv_version = any_row.get('resolver', '')
        self.name = 'S0 descriptor resolver %s (%s%s)' % (
            self.csv_version, os.path.relpath(verdicts_csv), ', Ghidra cross-check required' if require_ghidra else '')

    def verdict(self, entry):
        src = self.name
        if self.csv_sha != self.sha256:
            return Verdict('UNRESOLVED', 'S0 verdicts were computed for image %s..., not %s...' % (
                self.csv_sha[:12], self.sha256[:12]), src)
        if self.csv_version != self.version:
            return Verdict('UNRESOLVED', 'S0 verdicts CSV is from %s, resolver is %s: regenerate with '
                           's0_resolver.py report' % (self.csv_version, self.version), src)
        r = self.rows.get((entry.address, entry.name))
        if r is None:
            return Verdict('UNRESOLVED', 'table %r at %#x is not in the S0 verdicts' % (entry.name, entry.address), src)
        detail = '; '.join(x for x in (
            'reasons ' + r['reasons'] if r['reasons'] else '',
            'notes ' + r['notes'] if r['notes'] else '',
            'decoders ' + r['decoders'] if r['decoders'] else '',
            'descriptors ' + r['descriptors'] if r['descriptors'] else '',
            'routines ' + r['routines'] if r['routines'] else '',
            'calls ' + r['call_sites'] if r['call_sites'] else '') if x)
        status = r['verdict']
        if status == 'VERIFIED' and self.require_ghidra and 'ghidra' not in r['decoders']:
            return Verdict('UNRESOLVED', 'VERIFIED without the Ghidra cross-check (required); ' + detail, src)
        return Verdict(status, detail, src)


if __name__ == '__main__':
    # Quick look-up: s0_gate.py <hex address> [name]
    from types import SimpleNamespace
    g = S0Gate(os.environ.get('ROM', '2017_WRX_FA20DIT_6MTread_image.bin'))
    a = int(sys.argv[1], 16)
    names = [n for (x, n) in g.rows if x == a] if len(sys.argv) < 3 else [sys.argv[2]]
    for n in names:
        print(n, '->', g.verdict(SimpleNamespace(address=a, name=n)))
