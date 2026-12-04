#!/usr/bin/env python3
"""Propose lookup-routine signatures for the S0 resolver (S0_DESCRIPTOR_RESOLVER.md section 5.3).

For each routine, decodes the function body with Capstone (SH2A + FPU, bounded window from the entry to the
next known function entry) and follows a small register-class dataflow:
  DESC   r4 on entry (and copies)
  P0..P16 the pointer loaded from descriptor offset k (mov.l @(k,DESC))
  N0, N8 the counts (movu.b @(0|8,DESC))
  IN5 / IN6  the r5 / r6 inputs
  V(Pk)  a value loaded through pointer Pk
It prints the proposed kind, per-axis and cell storage types, and the evidence lines (every instruction that
touches a classified register), for a human to read before setting reviewed=True in s0_routines.py.
This tool only proposes; it never edits s0_routines.py.

Usage (repo root, devbox):
  devbox run -- python3 Findings/LF79103P/tools/s0_propose.py 0x1AF974 [...]   print proposals (S0_PROPOSE=-v: evidence)
  devbox run -- python3 Findings/LF79103P/tools/s0_propose.py --csv           regenerate data/s0_routines.csv for
                                                                               every routine called with a descriptor
                                                                               candidate in r4
Read-only against the ROM.
"""
import bisect, csv, os, re, sys
import capstone

HERE = os.path.dirname(os.path.abspath(__file__))
ROM = os.environ.get('ROM', '2017_WRX_FA20DIT_6MTread_image.bin')
b = open(ROM, 'rb').read()
md = capstone.Cs(capstone.CS_ARCH_SH, capstone.CS_MODE_SH2A | capstone.CS_MODE_BIG_ENDIAN | capstone.CS_MODE_SHFPU)
with open(os.path.join(os.path.dirname(HERE), 'data', 'functions.csv')) as f:
    ENTRIES = sorted(int(r['address'], 16) for r in csv.DictReader(f))

REG = r'(r1[0-5]|r[0-9])'


def unsafe(a):
    """Capstone 5.0.6 segfaults on 0x3nn9 bit-op first words with sub-op nibble 7, 8, 9 or E."""
    w = int.from_bytes(b[a:a + 2], 'big')
    return (w & 0xF00F) == 0x3009 and (b[a + 2] >> 4) in (7, 8, 9, 0xE)


def body(entry, limit=0x500):
    i = bisect.bisect_right(ENTRIES, entry)
    end = min(ENTRIES[i] if i < len(ENTRIES) else entry + limit, entry + limit)
    a, out = entry, []
    while a < end:
        ins = None if unsafe(a) else next(md.disasm(b[a:a + 4], a), None)
        if ins is None:
            out.append((a, '.word', b[a:a + 2].hex()))
            a += 2
            continue
        out.append((a, ins.mnemonic, ins.op_str))
        a += ins.size
    return out


def propose(entry):
    """Register-class dataflow over the linear body. Value classes: V(Pk) = loaded with a sign-extending
    mov.b / mov.w / mov.l; U(Pk) = loaded with movu.* or zero-extended. Sign evidence per pointer:
      unsigned: movu, extu, mulu (on a raw value), cmp/hi|hs
      signed:   exts, muls (on a raw value), cmp/ge|gt between two raw values
    The dataflow ignores control flow, so mixed evidence is reported as '?' (hand review)."""
    cls = {'r4': 'DESC', 'r5': 'IN5', 'r6': 'IN6'}
    ev, fields, loads, sig = [], set(), {}, {}

    def mark(c, e):
        p = c[2:-1] if c and c[:2] in ('V(', 'U(') else c
        if p:
            sig.setdefault(p, set()).add(e)
    for a, m, o in body(entry):
        ops = [x.strip() for x in re.split(r',(?![^()]*\))', o)] if o else []
        regs = re.findall(REG + r'\b', o)
        touched = [cls.get(r) for r in regs if cls.get(r)]
        dst = ops[-1] if ops and re.fullmatch(REG, ops[-1]) else None
        src_mem = next((x for x in ops[:-1] if x.startswith('@')), None) if len(ops) > 1 else None
        newcls = None
        if src_mem and dst:
            mm = re.fullmatch(r'@\((-?\d+),' + REG + r'\)', src_mem) or \
                re.fullmatch(r'@()' + REG, src_mem)             # @Rn = displacement 0
            base = None
            if mm and cls.get(mm.group(2)) == 'DESC':
                k = int(mm.group(1) or 0)
                fields.add((k, m))
                newcls = ('P%d' % k) if m == 'mov.l' else ('N%d' % k)
            else:
                ptr = [cls.get(r) for r in re.findall(REG, src_mem) if (cls.get(r) or '').startswith('P')]
                if ptr:
                    base = ptr[0]
            if base and newcls is None:
                loads.setdefault(base, set()).add(m)
                if m.startswith('movu'):
                    newcls = 'U(%s)' % base
                    mark(base, 'movu')
                else:
                    newcls = 'V(%s)' % base
        elif m in ('extu.b', 'extu.w', 'exts.b', 'exts.w') and len(ops) == 2:
            c = cls.get(ops[0])
            if c in ('IN5', 'IN6'):
                mark(c, m[:4])
                newcls = c
            elif c and c[:2] in ('V(', 'U('):
                mark(c, m[:4])
                newcls = ('U(' if m.startswith('extu') else 'V(') + c[2:]
        elif m == 'mov' and len(ops) == 2 and re.fullmatch(REG, ops[0]):
            newcls = cls.get(ops[0])
        elif m == 'add' and dst and (cls.get(dst) or '').startswith('P'):
            newcls = cls.get(dst)
        elif m in ('mulu.w', 'muls.w') and len(ops) == 2:
            for r in ops:
                if (cls.get(r) or '').startswith('V('):
                    mark(cls[r], m[:4])
        elif m.startswith('cmp/') and len(ops) == 2:
            c1, c2 = cls.get(ops[0]), cls.get(ops[1])
            if m in ('cmp/hi', 'cmp/hs'):
                for c in (c1, c2):
                    if c and c[:2] in ('V(', 'U('):
                        mark(c, 'ucmp')
            elif m in ('cmp/ge', 'cmp/gt') and c1 and c1 == c2 and c1.startswith('V('):
                mark(c1, 'scmp')
        if dst and not m.startswith(('cmp', 'tst')):
            if newcls:
                cls[dst] = newcls
            else:
                cls.pop(dst, None)
        if touched or newcls:
            ev.append('  %06x: %-9s %-22s %s' % (a, m, o, ' '.join(sorted(set(filter(None, touched + [newcls]))))))
    kind = layout = '?'
    if fields == {(0, 'movu.b'), (4, 'mov.l'), (8, 'movu.b'), (12, 'mov.l'), (16, 'mov.l')}:
        kind, layout = '3D', 'A'
    elif fields == {(0, 'movu.b'), (4, 'mov.l'), (8, 'mov.l')}:
        kind, layout = '2D', 'A'
    elif fields == {(0, 'mov.l'), (4, 'mov.l'), (8, 'movu.b')}:
        kind, layout = '2D', 'B'
    return kind, layout, fields, loads, sig, ev


WIDTH = {'b': 8, 'w': 16, 'l': 32}
UNSIGNED, SIGNED = {'movu', 'extu', 'mulu', 'ucmp'}, {'exts', 'muls', 'scmp'}


def typ(mnems, evidence):
    if any(m.startswith('fmov') for m in mnems):
        return 'float'
    ws = {WIDTH[m[-1]] for m in mnems if re.match(r'movu?\.[bwl]$', m)}
    if len(ws) != 1:
        return '?'
    w = ws.pop()
    u, s = bool(evidence & UNSIGNED), bool(evidence & SIGNED)
    return ('uint%d' if u and not s else 'int%d' if s and not u else '?int%d') % w


def proposal(entry):
    kind, layout, fields, loads, sig, ev = propose(entry)
    axis_y, axis_x, data = {'A': ('P4', 'P12', 'P16') if kind == '3D' else (None, 'P4', 'P8'),
                            'B': (None, 'P4', 'P0')}.get(layout, (None, 'P4', 'P8'))

    def t(p, inp):
        return typ(loads.get(p, set()), sig.get(p, set()) | (sig.get(inp, set()) if inp else set()))
    prop = {'kind': kind, 'layout': layout, 'x_axis': t(axis_x, 'IN6' if kind == '3D' else 'IN5'), 'cell': t(data, None)}
    if kind == '3D':
        prop['y_axis'] = t(axis_y, 'IN5')
    return prop, fields, loads, sig, ev


def write_csv():
    sys.path.insert(0, HERE)
    import s0_resolver as s0
    rom = s0.Rom.load(ROM)
    code = s0.Code(rom)
    cand = {d.addr for d in s0.structural_candidates(rom)}
    calls = {}
    for c in code.calls():
        if c.routine is not None and c.r4 in cand:
            calls[c.routine] = calls.get(c.routine, 0) + 1
    path = os.path.join(os.path.dirname(HERE), 'data', 's0_routines.csv')
    with open(path, 'w', newline='') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(['routine', 'kind', 'layout', 'y_axis', 'x_axis', 'cell', 'status', 'candidate_calls'])
        for r in sorted(calls):
            p = proposal(r)[0]
            amb = p['kind'] == '?' or any(v.startswith('?') for v in p.values())
            w.writerow(['%#x' % r, p['kind'], p['layout'], p.get('y_axis', ''), p['x_axis'], p['cell'],
                        'ambiguous' if amb else 'auto', calls[r]])
    print('%d routines -> %s' % (len(calls), os.path.relpath(path)))


def main(argv):
    if argv[1:] == ['--csv']:
        return write_csv()
    for x in argv[1:]:
        entry = int(x, 16)
        prop, fields, loads, sig, ev = proposal(entry)
        print('%#x proposed %s' % (entry, prop))
        print('  fields %s' % sorted(fields))
        print('  loads %s' % {k: sorted(v) for k, v in sorted(loads.items())})
        print('  sign %s' % {k: sorted(v) for k, v in sorted(sig.items())})
        if '-v' in os.environ.get('S0_PROPOSE', ''):
            print('\n'.join(ev))


if __name__ == '__main__':
    main(sys.argv)
