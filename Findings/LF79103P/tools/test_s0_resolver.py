#!/usr/bin/env python3
"""Regression tests for the S0 descriptor resolver (S0_DESCRIPTOR_RESOLVER.md section 9, T0-T5).

Usage (repo root):  python3 Findings/LF79103P/tools/test_s0_resolver.py
Environment: ROM (default 2017_WRX_FA20DIT_6MTread_image.bin). Exits non-zero on any failure.
Read-only: negative cases mutate an in-memory copy only; the image file is never opened for writing.
"""
import ast, filecmp, hashlib, os, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import s0_resolver as s0  # noqa: E402
from s0_routines import ROUTINES  # noqa: E402

ROM_PATH = os.environ.get('ROM', '2017_WRX_FA20DIT_6MTread_image.bin')
fails = 0


def check(cond, msg):
    global fails
    print(('PASS ' if cond else 'FAIL ') + msg)
    if not cond:
        fails += 1


def sha(path):
    with open(path, 'rb') as f:
        return hashlib.sha256(f.read()).hexdigest()


def verify_findings_tables():
    """desc3d / desc2d / scalars dict literals, parsed from verify_findings.py (no drift)."""
    tree = ast.parse(open(os.path.join(HERE, 'verify_findings.py')).read())
    out = {}
    for node in ast.walk(tree):
        if isinstance(node, ast.Assign) and len(node.targets) == 1 and isinstance(node.targets[0], ast.Name) \
                and node.targets[0].id in ('desc3d', 'desc2d', 'scalars'):
            out[node.targets[0].id] = ast.literal_eval(node.value)
    return out


def row(**kw):
    base = dict(name='(test)', type='3D', storagetype='int8', storageaddress='0x102CC', sizex='16', sizey='22',
                axis_x_address='0x105BE', axis_y_address='0x10592', scaling_expression='x/2')
    base.update(kw)
    return base


def verdict_at(res, addr):
    rows = [r for r in res.defs if int(r['storageaddress'], 16) == addr]
    return res.verdict(rows[0]) if rows else None


def main():
    # T0 - stock image, unchanged by the run
    sha_before = sha(ROM_PATH)
    mtime_before = os.stat(ROM_PATH).st_mtime_ns
    check(sha_before == s0.STOCK_SHA256, 'T0 image SHA-256 is the stock LF79103P read')
    res = s0.Resolver(s0.Rom.load(ROM_PATH))

    # T1 - Base Timing anchor
    bt = {0x65B78: (0x102CC, 0xD19BA), 0x65B8C: (0x1042C, 0xD19AE),
          0x65BA0: (0x1000C, 0xD19D6), 0x65BB4: (0x1016C, 0xD19CA)}
    sig = ROUTINES.get(0x1B4088, {})
    check(sig.get('reviewed') and (sig['kind'], sig['y_axis'], sig['x_axis'], sig['cell']) ==
          ('3D', 'uint16', 'uint16', 'int8'), 'T1 routine 0x1B4088 reviewed: 3D, uint16 axes, int8 cells')
    for d, (data, site) in bt.items():
        D = res.desc.get(d)
        ok = D is not None and (D.kind, D.nx, D.ny, D.x_axis, D.y_axis, D.data) == \
            ('3D', 16, 22, 0x105BE, 0x10592, data)
        check(ok, 'T1 descriptor %#x: 3D 16x22, X 0x105BE, Y 0x10592, data %#x' % (d, data))
        calls = res.desc_calls.get(d, [])
        check(any(c.r4_site == site and c.how == 'movi20' and c.routine == 0x1B4088 for c in calls),
              'T1   loaded by MOVI20 at %#x into r4, call to 0x1B4088' % site)
        v = verdict_at(res, data)
        check(v is not None and v.verdict == 'VERIFIED', 'T1   table %#x VERIFIED (%s)' % (
            data, v and (v.verdict + ' ' + ';'.join(v.reasons))))

    # T2 - reproduce the verify_findings.py descriptor and scalar checks
    vf = verify_findings_tables()
    check(len(vf.get('desc3d', {})) == 10 and len(vf.get('desc2d', {})) == 6 and len(vf.get('scalars', {})) == 7,
          'T2 parsed verify_findings.py: 10 desc3d, 6 desc2d, 7 scalars')
    for d, (data, xa, ya, nx, ny, site) in vf['desc3d'].items():
        D = res.desc.get(d)
        ok = D is not None and (D.kind, D.data, D.x_axis, D.y_axis, D.nx, D.ny) == ('3D', data, xa, ya, nx, ny)
        ok = ok and any(c.r4_site == site for c in res.desc_calls.get(d, []))
        check(ok, 'T2 desc3d %#x -> data %#x, %dx%d, site %#x' % (d, data, nx, ny, site))
    for d, (data, ax, n, site) in vf['desc2d'].items():
        D = res.desc.get(d)
        ok = D is not None and (D.kind, D.data, D.x_axis, D.nx) == ('2D', data, ax, n)
        ok = ok and any(c.r4_site == site for c in res.desc_calls.get(d, []))
        check(ok, 'T2 desc2d %#x -> data %#x, n=%d, site %#x' % (d, data, n, site))
    for data in sorted({v[0] for v in vf['desc3d'].values()} | {v[0] for v in vf['desc2d'].values()}):
        v = verdict_at(res, data)
        check(v is not None and v.verdict == 'VERIFIED', 'T2 table %#x VERIFIED (%s)' % (
            data, v and (v.verdict + ' ' + ';'.join(v.reasons))))
    for a, site in vf['scalars'].items():
        check(site in res.const.get(a, []), 'T2 scalar %#x referenced by constant load at %#x' % (a, site))
    p = subprocess.run([sys.executable, os.path.join(HERE, 'verify_findings.py'), ROM_PATH],
                       capture_output=True, text=True)
    check(p.returncode == 0 and '\n0 failure(s)' in p.stdout, 'T2 verify_findings.py: 0 failure(s)')

    # T3 - alias: one table, three descriptors
    v = verdict_at(res, 0x107E8)
    check(v.verdict == 'VERIFIED' and v.descriptors == [0x65CC0, 0x65CCC, 0x6BA50],
          'T3 0x107E8 VERIFIED with descriptors 0x65CC0 0x65CCC 0x6BA50 (alias, not OVERLAP)')

    # T4 - negative cases
    def expect(v, reason, label):
        check(v.verdict == 'MISMATCH' and reason in v.reasons if reason not in ('NO_DESCRIPTOR',)
              else v.verdict == 'UNRESOLVED' and reason in v.reasons,
              'T4 %s -> %s (%s %s)' % (label, reason, v.verdict, ';'.join(v.reasons)))
    expect(res.verdict(row(storageaddress='0x102CD')), 'OFFSET_INTO_OBJECT', '(a) definition at 0x102CC+1')
    expect(res.verdict(row(sizex='15')), 'DIMS', '(b) Base Timing sizex 15')
    expect(res.verdict(row(storagetype='uint8')), 'CELL_TYPE', '(c) Base Timing as uint8')
    expect(res.verdict(row(storageaddress='0x7FFF0', axis_x_address='', axis_y_address='')),
           'NO_DESCRIPTOR', '(f) address with no references')
    stock = bytearray(res.rom.b)

    def mutated(patch):
        b = bytearray(stock)
        patch(b)
        return s0.Resolver(s0.Rom(b))
    r_d = mutated(lambda b: b.__setitem__(0x65B78, 23))
    expect(verdict_at(r_d, 0x102CC), 'DIMS', '(d) copy: ny byte of 0x65B78 = 23')
    r_e = mutated(lambda b: b.__setitem__(slice(0x65B8C + 16, 0x65B8C + 20), (0x102CC + 0x10).to_bytes(4, 'big')))
    expect(verdict_at(r_e, 0x102CC), 'OVERLAP', '(e) copy: 0x65B8C data pointer -> 0x102DC')

    def swap_axis(b):
        b[0x105BE:0x105C2] = b[0x105C0:0x105C2] + b[0x105BE:0x105C0]
    r_g = mutated(swap_axis)
    expect(verdict_at(r_g, 0x102CC), 'AXIS_ORDER', '(g) copy: first two X-axis cells swapped')

    # T5 - determinism
    with tempfile.TemporaryDirectory() as t:
        a, b = os.path.join(t, 'a'), os.path.join(t, 'b')
        s0.write_reports(res, a)
        s0.write_reports(s0.Resolver(s0.Rom.load(ROM_PATH)), b)
        names = sorted(os.listdir(a))
        same = names == sorted(os.listdir(b)) and all(filecmp.cmp(os.path.join(a, n), os.path.join(b, n), False)
                                                       for n in names)
        check(same and len(names) == 3, 'T5 two runs give byte-identical %s' % ' '.join(names))

    check(sha(ROM_PATH) == sha_before and os.stat(ROM_PATH).st_mtime_ns == mtime_before,
          'T0 image unchanged after the run (SHA-256 and mtime)')
    print('\n%d failure(s)' % fails)
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main())
