#!/usr/bin/env python3
"""Regression tests for the S0 descriptor resolver (S0_DESCRIPTOR_RESOLVER.md section 9, T0-T15).

Usage (repo root):  python3 Findings/LF79103P/tools/test_s0_resolver.py
Environment: ROM (default 2017_WRX_FA20DIT_6MTread_image.bin). Exits non-zero on any failure.
Read-only: negative cases mutate an in-memory copy only; the image file is never opened for writing.
"""
import ast, csv, filecmp, hashlib, os, subprocess, sys, tempfile

sys.dont_write_bytecode = True   # never leave __pycache__ in the repo (incl. write_pipeline/)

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
        check(same and len(names) == 5, 'T5 two runs give byte-identical %s' % ' '.join(names))

    # T6 - indirect cases: UNRESOLVED with the right reason without the harness (never guessed), VERIFIED only
    # through the harness rows
    static = s0.Resolver(s0.Rom.load(ROM_PATH), harness_csv=None)
    for addr, reason, label in ((0x62B42, 'ARRAY_MEMBER', 'U-02 descriptor reached only through an array base'),):
        v = verdict_at(static, addr)
        check(v.verdict == 'UNRESOLVED' and reason in v.reasons,
              'T6 static only: %#x %s -> UNRESOLVED %s (%s %s)' % (addr, label, reason, v.verdict, ';'.join(v.reasons)))
        v = verdict_at(res, addr)
        check(v.verdict == 'VERIFIED' and any('harness:' in n for n in v.notes),
              'T6 with the harness CSV: %#x VERIFIED through harness rows (%s)' % (addr, ';'.join(v.notes)))

    # T7 - dataflow and lookup classes added in M2
    cases = ((0x46026, 0x16B3BA, 'D-01: movi20s+add call target'),
             (0x47238, 0x1684A2, 'D-09: hoisted jsr @r13 (callee-saved ABI)'),
             (0x161E2, 0xDE4FA, 'D-28: target resolved through predecessor merge'),
             (0x3DDCE, 0xFCC46, 'D-36: implicit-axis curve 0x75CC, data pointer in r4'),
             (0x3DDEE, 0xFCC54, 'D-37: implicit-axis call through r10 (recursive-descent decode)'),
             (0x63098, 0x78406, 'IAT sensor scaling: layout B descriptor, routine 0x7408'))
    for addr, call, label in cases:
        v = verdict_at(res, addr)
        check(v.verdict == 'VERIFIED' and call in v.calls, 'T7 %#x VERIFIED via call %#x (%s) (%s %s)' % (
            addr, call, label, v.verdict, ';'.join(v.reasons)))
    v = verdict_at(res, 0x37C0A)
    check(v.verdict == 'VERIFIED' and 'BITS:5,6' in v.notes and 0x109248 in v.calls,
          'T7 EGR Enable 0x37C0A VERIFIED: byte bit ops, bit 5 at 0x109248 and bit 6 at 0x77A84 (%s)' % v.notes)
    for addr, width in ((0x1071E, 'ld1'), (0x107CC, 'ldu2')):
        v = verdict_at(res, addr)
        acc_note = next((n for n in v.notes if n.startswith('ACCESS:')), '')
        check(v.verdict == 'VERIFIED' and width in acc_note.split(':', 1)[1].split(','),
              'T7 1D %#x VERIFIED by a %s read at the address (%s)' % (addr, width, v.notes))
    v = verdict_at(res, 0x35286)
    check(v.verdict == 'VERIFIED' and 0x10A310 in v.calls,
          'T7 D-17 0x35286 VERIFIED: byte read at 0x10A310 past a conditional branch (%s)' % v.verdict)
    v = verdict_at(res, 0x2431A)
    check(v.verdict == 'VERIFIED' and 0xC9F58 in v.calls and 'ACCESS:gbr2' in ';'.join(v.notes),
          'T7 G-01 0x2431A VERIFIED: mov.w @(4,gbr) at 0xC9F58, GBR = 0x24316 (%s %s)' % (v.verdict, v.notes))
    expect(res.verdict(row(type='1D', storagetype='uint16', storageaddress='0x1071E', sizex='', sizey='',
                           axis_x_address='', axis_y_address='')), 'ACCESS_WIDTH', '(h) 1D byte switch as uint16')

    # T8 - signatures and coverage
    with open(os.path.join(os.path.dirname(HERE), 'data', 's0_routines.csv'), newline='') as f:
        auto = {int(r['routine'], 16): r for r in csv.DictReader(f)}
    contra = []
    for a, sig in ROUTINES.items():
        r = auto.get(a)
        if r is None or r['status'] != 'auto':
            continue
        keys = ('kind', 'x_axis', 'cell') + (('y_axis',) if sig['kind'] == '3D' else ())
        if any((r[k] or None) != sig.get(k) for k in keys) or (r['layout'] or 'A') != (sig.get('layout') or 'A'):
            contra.append(hex(a))
    check(not contra, 'T8 no unambiguous proposal (s0_propose.py) contradicts a hand review %s' % contra)
    vs = res.verdicts()
    count = {}
    for v in vs:
        count[v.verdict] = count.get(v.verdict, 0) + 1
    print('INFO coverage over %d tables: %s' % (len(vs), ' '.join('%s=%d' % kv for kv in sorted(count.items()))))
    mism = [v for v in vs if v.verdict == 'MISMATCH']
    check(not mism, 'T8 no MISMATCH on the stock definitions %s' % [hex(v.storageaddress) for v in mism][:10])
    items = s0.plan_items_by_addr()
    pv = {}
    for v in vs:
        if v.storageaddress in items:
            pv[v.verdict] = pv.get(v.verdict, 0) + 1
    print('INFO plan items with an address: %s' % ' '.join('%s=%d' % kv for kv in sorted(pv.items())))

    # T9 - harness CSV ingest (section 7): one good row, one row whose data disagrees with the bytes
    v = verdict_at(res, 0x44570)
    check(v.verdict == 'VERIFIED' and any(n.startswith('PROVENANCE:') and 'harness:emulator' in n for n in v.notes),
          'T9 D-14 0x44570 VERIFIED through a harness row (%s %s)' % (v.verdict, ';'.join(v.notes)))
    with tempfile.TemporaryDirectory() as t:
        fx = os.path.join(t, 'refs.csv')
        with open(fx, 'w', newline='') as f:
            f.write('site,descriptor,routine,index,data,method,evidence,commit\n'
                    '0xd97b0,0x66490,0x1afaf4,,0x1ac80,emulator,fixture,0\n'
                    '0xd97e2,0x6649c,0x1afaf4,,0x1ac80,emulator,fixture,0\n')
        r9 = s0.Resolver(s0.Rom.load(ROM_PATH), harness_csv=fx)
    good, bad = verdict_at(r9, 0x1AC80), verdict_at(r9, 0x1ACA0)
    check(good.verdict == 'MISMATCH' and 'HARNESS_DISAGREES' in good.reasons,
          'T9 fixture: row claiming 0x6649C -> data 0x1AC80 (bytes say 0x1ACA0) flags 0x1AC80 HARNESS_DISAGREES '
          '(%s %s)' % (good.verdict, ';'.join(good.reasons)))
    check(r9.harness_rows == 2 and bad.verdict != 'MISMATCH',
          'T9 fixture: 2 rows read; the disagreeing row is not used as a reference for 0x1ACA0 (%s)' % bad.verdict)

    # T10 - M3 endpoints: Base Timing inputs and output (each hop checked by hand in the disassembly)
    import s0_endpoints
    ep = s0_endpoints.Endpoints(res)
    for call in (0xD19B4, 0xD19C0, 0xD19D0, 0xD19DC):
        y, x, o = ep.value(call, 5), ep.value(call, 6), ep.output(call)
        check(y == ['ram:0xfff8d424/2 via 0xd2a94'] and x == ['ram:0xfff8b3e6/2 via 0xd2a94'] and
              o == ['ram:0xfff8abec/1 via 0xd2a94'],
              'T10 Base Timing call %#x: Y = RAM 0xFFF8D424 (RPM), X = RAM 0xFFF8B3E6 (GBR+6), result -> RAM byte '
              '0xFFF8ABEC through stack argument +24 (%s | %s | %s)' % (call, y, x, o))

    # T11 - M5 cross-check is complete and current: every instruction agrees with Ghidra, every routine body
    # agrees Ghidra vs Capstone, and every VERIFIED verdict with a direct reference carries +ghidra
    with open(s0.XCHECK_CSV, newline='') as f:
        xc = list(csv.DictReader(f))
    with open(s0.XCHECK_ROUTINES, newline='') as f:
        xr = list(csv.DictReader(f))
    check(xc and all(r['agree'] == '1' for r in xc), 'T11 own decoder vs Ghidra: %d instructions, %d disagree' % (
        len(xc), sum(r['agree'] != '1' for r in xc)))
    check(xr and all(r['ghidra_vs_capstone_mismatches'] == '0' for r in xr),
          'T11 routine bodies Ghidra vs Capstone: %d routines, %d instructions, 0 mismatches' % (
              len(xr), sum(int(r['instructions']) for r in xr)))
    lacking = [hex(v.storageaddress) for v in vs if res.evidence_class(v) == 'static']
    check(not lacking, 'T11 every VERIFIED table with a static chain is Ghidra cross-checked %s' % lacking[:8])
    emu_only = sorted({v.storageaddress for v in vs if res.evidence_class(v) == 'emulator-only'})
    check(emu_only == [0x62B06, 0x62B12, 0x62B1E, 0x62B2A, 0x62B36, 0x62B42],
          'T11 emulator-only VERIFIED tables are exactly the six Vehicle Speed Limit array members %s'
          % [hex(x) for x in emu_only])
    # static claims must never contradict the emulator: at a site where the harness saw several descriptors, no
    # direct (static) reference may claim one constant; where it saw one, a static claim must be that one
    seen = {}
    with open(s0.HARNESS_CSV, newline='') as f:
        for h in csv.DictReader(f):
            seen.setdefault(int(h['site'], 16), set()).add(int(h['descriptor'], 16))
    direct = {}
    for d_, cs in res.desc_calls.items():
        for c_ in cs:
            if c_.provenance == 'direct':
                direct.setdefault(c_.call, set()).add(d_)
    for d_, cs in res.implicit.items():
        for c_ in cs:
            if c_.provenance == 'direct':
                direct.setdefault(c_.call, set()).add(d_)
    multi = sorted(hex(s) for s, ds in seen.items() if len(ds) > 1 and s in direct)
    differ = sorted(hex(s) for s, ds in seen.items() if len(ds) == 1 and s in direct and not direct[s] <= ds
                    and not (res.ram_desc and direct[s] <= {k for k in res.ram_desc}))
    check(not multi and not differ, 'T11 static references agree with the emulator: none at %d multi-descriptor sites, '
          'none differing at single-descriptor sites (%s %s)' % (sum(len(ds) > 1 for ds in seen.values()), multi, differ))
    st11 = verdict_at(static, 0x16182)
    check(st11.verdict == 'VERIFIED', 'T11 D-31 0x16182 VERIFIED statically (spilled call target via the per-function '
          'fixpoint), not only through the harness (%s %s)' % (st11.verdict, st11.reasons))
    for addr in (0x2C0FA, 0x2C23A):
        v = verdict_at(res, addr)
        check(res.evidence_class(v) == 'static+ghidra', 'T11 Idle Base Air %#x: static+ghidra (%s)' % (
            addr, res.evidence_class(v)))
    # the four tables that lost and regained evidence sites across the functions.csv cleanups: each must be
    # static+ghidra and every one of its evidence instructions must be in the Ghidra cross-check
    xc_ok = {int(r['addr'], 16) for r in xc if r['agree'] == '1'}
    # reads in functions added to functions.csv by the harness (3b96d3d): must be found and Ghidra cross-checked
    for addr, want in ((0x235AD, (0x1E7462, 0x1E90A0)), (0x64604, (0x1E5572, 0x1E55B8, 0x1E55D6)),
                       (0x64606, (0x1E557C, 0x1E55C2, 0x1E55E0))):
        v = verdict_at(res, addr)
        check(all(s in v.calls and s in xc_ok for s in want),
              'T11 %#x reads %s found and Ghidra cross-checked' % (addr, ' '.join(map(hex, want))))
    for addr in (0x235AD, 0x64604, 0x64606, 0x625C3):
        v = verdict_at(res, addr)
        sites = res.evidence_sites(v)
        missing = sorted(hex(a) for a in sites - xc_ok)
        check(res.evidence_class(v) == 'static+ghidra' and sites and not missing,
              'T11 %s %#x: static+ghidra, %d evidence instructions all Ghidra cross-checked (reads at %s) %s' % (
                  v.name, addr, len(sites), ' '.join(map(hex, v.calls)), missing[:6]))

    # T12 - contract with the WS1 consumer (write_pipeline.resolver.S0CsvResolver reads data/s0_verdicts.csv and
    # data/s0_descriptors.csv): the S0 outputs load, give the expected verdicts, and pass WS1's example edit under
    # policy require-verified through pipeline.run
    from types import SimpleNamespace
    import json
    from write_pipeline import pipeline
    from write_pipeline.resolver import S0CsvResolver
    from write_pipeline.tablemap import TableMap
    stock = open(ROM_PATH, 'rb').read()
    g = S0CsvResolver(s0.VERDICTS_CSV_DEFAULT, s0.STOCK_SHA256)
    v = g.verdict(SimpleNamespace(address=0x31DD4, name='Catalyst Heating Maximum Time'))
    check(v.status == 'VERIFIED' and 'ghidra' in v.detail, 'T12 WS1 S0CsvResolver: 0x31DD4 VERIFIED, decoders include '
          'ghidra (%s)' % (v,))
    v = g.verdict(SimpleNamespace(address=0x102CC, name='Base Timing (EGR Active, TGV Open)'))
    check(v.status == 'VERIFIED', 'T12 WS1 S0CsvResolver: Base Timing 0x102CC VERIFIED')
    check(g.axis_type(0x105BE, 16) == 'uint16' and g.axis_type(0x10592, 22) == 'uint16',
          'T12 WS1 S0CsvResolver.axis_type: Base Timing axes 0x105BE/16 and 0x10592/22 are uint16')
    ex = os.path.join(HERE, 'write_pipeline', 'examples', 'one_cell_test_edit.json')
    try:
        r = pipeline.run(stock, json.load(open(ex)), TableMap(s0.TABLE_MAP), resolver=g, policy='require-verified')
        ok = r is not None
    except Exception as e:  # noqa: BLE001
        ok = False
        print('     pipeline error: %s' % e)
    check(ok, 'T12 pipeline.run of the WS1 example edit with S0CsvResolver and policy require-verified')
    import write_pipeline.resolver as wpr
    if hasattr(wpr, 'POLICY_REQUIRE_GHIDRA'):
        try:
            ok = pipeline.run(stock, json.load(open(ex)), TableMap(s0.TABLE_MAP), resolver=g,
                              policy=wpr.POLICY_REQUIRE_GHIDRA) is not None
        except Exception as e:  # noqa: BLE001
            ok = False
            print('     pipeline error: %s' % e)
        check(ok, 'T12 the same edit passes WS1 policy %s (decoders carry +ghidra)' % wpr.POLICY_REQUIRE_GHIDRA)

    # T13 - DTC switch pairs (plan item U-06): enable bit in the 0x4CA70 bitmap + fail-safe bit in the 0x632F0 bitmap
    for addr, name in ((0x4CA82, 'P0400'), (0x4CAC8, 'P0403')):
        v = next(x for x in vs if x.storageaddress == addr and '(%s)' % name in x.name)
        check(v.verdict == 'VERIFIED' and v.descriptors == [0x4CA70, 0x632F0] and v.ghidra,
              'T13 %s %#x VERIFIED: bitmaps 0x4CA70 / 0x632F0 (stride 0x16880), Ghidra cross-checked (%s)' % (
                  name, addr, ';'.join(v.notes)))
    dtc = [x for x in vs if any(n.startswith('DTC_PAIR:') for n in x.notes)]
    check(len(dtc) == 228 and all(x.verdict == 'VERIFIED' for x in dtc), 'T13 all 228 DTC switch pairs VERIFIED')
    base = next(r for r in res.defs if r['name'].startswith('(P0400)'))
    bad_mask = dict(base, mask='03')
    v = res.verdict(bad_mask)
    check(v.verdict == 'MISMATCH' and 'MASK' in v.reasons, 'T13 negative: two-bit mask -> MISMATCH MASK (%s)' % v.reasons)
    v = res.verdict(dict(base, skipCells='92279'))
    check(v.verdict != 'VERIFIED', 'T13 negative: stride that matches no pair of bitmap bases -> not VERIFIED (%s %s)'
          % (v.verdict, v.reasons))

    # T14 - round 3: delay-slot reads, RAM copy, layout B 3D, implicit uint32 curve
    v = verdict_at(res, 0x62BB8)
    check(v.verdict == 'VERIFIED' and 0x82E4A in v.calls,
          'T14 P0088 Rail Pressure High Limit 0x62BB8 VERIFIED: mov.w @r4,r4 in the delay slot of jsr at 0x82E48')
    v = verdict_at(res, 0x63126)
    check(v.verdict == 'VERIFIED' and 0x7A966 in v.calls, 'T14 Rail Pressure Sensor Maximum 0x63126 VERIFIED: '
          'mov.w @r5,r5 in the delay slot of jsr at 0x7A964')
    check(res.ram == (0xFFF84000, 0xFFF88984, 0x1F09F8), 'T14 start-up copy derived from FUN_0008A4BC: ROM 0x1F09F8 -> '
          'RAM 0xFFF84000..0xFFF88984 (%s)' % (res.ram and [hex(x) for x in res.ram]))
    d = res.desc.get(0x1F23FC)
    check(res.ram_desc.get(0x1F23FC) == 0xFFF85A04 and d is not None and (d.nx, d.x_axis, d.data) == (16, 0x40E24, 0x33DE6),
          'T14 RAM descriptor 0xFFF85A04 (call 0x12AD82) = ROM 0x1F23FC: n=16, axis 0x40E24, data 0x33DE6')
    v = verdict_at(res, 0x643D0)
    check(v.verdict == 'VERIFIED' and any(res.desc[x].layout == 'B3' for x in v.descriptors),
          'T14 Injector 2/4 Rail Pressure Offset 0x643D0 VERIFIED through layout B 3D descriptor 0x6D12C (routine 0x684C)')
    v = verdict_at(res, 0x30F64)
    check(v.verdict == 'VERIFIED' and 0x6A74 in v.routines, 'T14 MAF Sensor Scaling 0x30F64 VERIFIED: implicit-axis '
          'curve 0x6A74, 64 uint32 cells')
    left = sorted({hex(x.storageaddress) for x in vs if x.verdict != 'VERIFIED'})
    check(left == [], 'T14 no table UNRESOLVED %s' % left)
    v = verdict_at(res, 0x45E6A)
    check(v.verdict == 'VERIFIED' and 0x6AEE8 in v.descriptors and 0x16A8BC in v.calls,
          'T14 0x45E6A VERIFIED: bt 0x16A8B8 at 0x16A88C enters movi20 #0x6AEE8,r4; jsr/n @r1 at 0x16A8BC '
          '(a linear decode through the pool at 0x16A898 is misaligned there) (%s %s)' % (v.verdict, v.reasons))
    check(0xD8294 not in res.code.insns,
          'T14 the data island at 0xD8294 (inside 0xD8054) is not decoded as code')
    v = verdict_at(res, 0x62AA6)
    check(v.verdict == 'VERIFIED' and v.descriptors == [0x72EBC, 0x72EC8] and
          'ALSO_READ_WITH_AXIS:0x62ae6 (identical values)' in v.notes,
          'T14 Accelerator Pedal Scaling 0x62AA6: shared by two descriptors (axes 0x62AC6 / 0x62AE6, identical '
          'values); VERIFIED with the second axis noted (%s %s)' % (v.verdict, v.notes))

    # T15 - two undefined B2 curves read by the selector 0x1D4CD8 (listed by the harness in 3b96d3d)
    b15 = res.rom.b
    for d_, data_ in ((0x1F81D4, 0x30F2D), (0x1F81E0, 0x30F3D)):
        D = res.desc.get(d_)
        check(D is not None and (D.layout, D.nx, D.x_axis, D.data) == ('B2', 16, 0x6284, data_) and
              res.routine_of(d_) == [0x7340],
              'T15 descriptor %#x: B2, 16 uint8 cells at %#x on shared axis 0x6284, routine 0x7340' % (d_, data_))
    check(b15[0x1D4CF0:0x1D4D06].hex() == 'd48dd28e424bd28ea0052200d48dd28b424bd28b2200' and
          [res.rom.u32(a) for a in (0x1D4F28, 0x1D4F2C, 0x1D4F30, 0x1D4F34)] == [0x1F81D4, 0x7340, 0xFFF8CD23, 0x1F81E0],
          'T15 selector 0x1D4CD8: FFF8CD1A bit3 picks 0x1F81D4 or 0x1F81E0, jsr/n 0x7340, result byte -> FFF8CD23')
    check(not any(0x30F2D <= int(r['storageaddress'], 16) <= 0x30F4C for r in res.defs),
          'T15 no definition covers 0x30F2D-0x30F4C (undefined tables)')

    check(sha(ROM_PATH) == sha_before and os.stat(ROM_PATH).st_mtime_ns == mtime_before,
          'T0 image unchanged after the run (SHA-256 and mtime)')
    print('\n%d failure(s)' % fails)
    return 1 if fails else 0


if __name__ == '__main__':
    sys.exit(main())
