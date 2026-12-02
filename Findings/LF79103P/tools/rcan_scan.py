#!/usr/bin/env python3
"""Scan the LF79103P ROM for PC-relative literal loads (mov.l @(disp,PC),Rn) whose literal lies in the
SH7254R RCAN-TL1 register windows, and label each with the channel/register name from the SH7254R
Group User's Manual: Hardware, Rev.4.00, section 31 (List of Registers).

Read-only against the ROM. Usage: ROM=<bin> python3 tools/rcan_scan.py [--csv out.csv]
"""
import os, struct, sys, bisect, csv, collections
ROM = os.environ.get('ROM', '2017_WRX_FA20DIT_6MTread_image.bin')
b = open(ROM, 'rb').read() if os.path.exists(ROM) else b''
BASES = {'RCAN_A': 0xFFFFD000, 'RCAN_B': 0xFFFFD800, 'RCAN_C': 0xFFFFE000}
CTRL = {0x000: 'MCR', 0x002: 'GSR', 0x004: 'BCR1', 0x006: 'BCR0', 0x008: 'IRR', 0x00A: 'IMR',
        0x00C: 'TEC/REC', 0x020: 'TXPR1/TXPR0', 0x028: 'TXCR1', 0x02A: 'TXCR0', 0x030: 'TXACK1',
        0x032: 'TXACK0', 0x038: 'ABACK1', 0x03A: 'ABACK0', 0x040: 'RXPR1', 0x042: 'RXPR0',
        0x048: 'RFPR1', 0x04A: 'RFPR0', 0x050: 'MBIMR1', 0x052: 'MBIMR0', 0x058: 'UMSR1',
        0x05A: 'UMSR0', 0x080: 'TTCR0', 0x084: 'CMAX_TEW', 0x086: 'RFTROFF', 0x088: 'TSR',
        0x08A: 'CCR', 0x08C: 'TCNTR', 0x090: 'CYCTR', 0x094: 'RFMK', 0x098: 'TCMR0',
        0x09C: 'TCMR1', 0x0A0: 'TCMR2', 0x0A4: 'TTTSEL', 0x600: 'MBESR', 0x602: 'MBECR'}
MBF = {0x00: 'CONTROL0_H', 0x02: 'CONTROL0_L', 0x04: 'LAFM0', 0x06: 'LAFM1', 0x08: 'DATA_01',
       0x0A: 'DATA_23', 0x0C: 'DATA_45', 0x0E: 'DATA_67', 0x10: 'CONTROL1', 0x12: 'TIMESTAMP'}

def label(v):
    for ch, base in BASES.items():
        off = v - base
        if 0 <= off < 0x800:
            if off in CTRL:
                return ch, CTRL[off]
            if 0x100 <= off < 0x500:
                mb, f = divmod(off - 0x100, 0x20)
                if f in MBF:
                    return ch, 'MB[%d].%s' % (mb, MBF[f])
                if 0x08 <= f <= 0x0F:
                    return ch, 'MB[%d].DATA byte%d' % (mb, f - 8)
                if f in (0x01, 0x03):
                    return ch, 'MB[%d].%s byte' % (mb, MBF[f - 1])
                if f in (0x05, 0x07):
                    return ch, 'MB[%d].%s byte' % (mb, MBF[f - 1])
                if f == 0x11:
                    return ch, 'MB[%d].CONTROL1 byte' % mb
                return ch, 'MB[%d]+0x%02X(gap)' % (mb, f)
            if 0x500 <= off < 0x600 or 0x604 <= off:
                return ch, 'reserved_0x%03X' % off
            return ch, 'off_0x%03X' % off
    return None

def funcs():
    f = []
    for r in csv.reader(open(os.path.join(os.path.dirname(__file__), '..', 'data', 'functions.csv'))):
        try:
            f.append(int(r[0], 16))
        except ValueError:
            pass
    return sorted(f)

def main():
    fs = funcs()
    rows = []
    for i in range(0, 0x200000 - 1, 2):
        w = struct.unpack('>H', b[i:i + 2])[0]
        if (w >> 12) != 0xD:           # mov.l @(disp,PC),Rn
            continue
        la = ((i + 4) & ~3) + (w & 0xFF) * 4
        if la + 4 > len(b):
            continue
        v = struct.unpack('>I', b[la:la + 4])[0]
        lab = label(v)
        if lab:
            k = bisect.bisect_right(fs, i) - 1
            rows.append((i, la, v, lab[0], lab[1], fs[k] if k >= 0 else 0))
    return rows

def write_map(path):
    """Emit the per-channel register map (control registers + 32 mailboxes).

    Mailbox field presence follows SH7254R manual sec. 31: every mailbox has CONTROL0_H/L, LAFM0/1,
    DATA_01..67, CONTROL1; TIMESTAMP (+0x12) exists in MB0-15, MB30, MB31; TTT (+0x14) in MB24-30;
    TTCONTROL (+0x16) in MB24-29.
    """
    with open(path, 'w', newline='') as f:
        w = csv.writer(f)
        w.writerow(['channel', 'offset', 'address', 'register'])
        for ch, base in BASES.items():
            for off, name in sorted(CTRL.items()):
                w.writerow([ch, '0x%03X' % off, '0x%08X' % (base + off), name])
            for mb in range(32):
                fields = sorted(MBF.items())
                fields = [(o, n) for o, n in fields if o != 0x12 or mb <= 15 or mb >= 30]
                if 24 <= mb <= 30:
                    fields.append((0x14, 'TTT'))
                if 24 <= mb <= 29:
                    fields.append((0x16, 'TTCONTROL'))
                for fo, fn in fields:
                    off = 0x100 + mb * 0x20 + fo
                    w.writerow([ch, '0x%03X' % off, '0x%08X' % (base + off), 'MB[%d].%s' % (mb, fn)])

if __name__ == '__main__':
    if '--map' in sys.argv:
        write_map(sys.argv[sys.argv.index('--map') + 1])
        sys.exit(0)
    rows = main()
    if '--csv' in sys.argv:
        out = sys.argv[sys.argv.index('--csv') + 1]
        with open(out, 'w', newline='') as f:
            w = csv.writer(f)
            w.writerow(['insn_addr', 'literal_addr', 'literal_value', 'channel', 'register', 'enclosing_function'])
            for r in rows:
                w.writerow(['%06x' % r[0], '%06x' % r[1], '%08X' % r[2], r[3], r[4], '%06x' % r[5]])
    c = collections.Counter((r[3], r[4]) for r in rows)
    for (ch, reg), n in sorted(c.items()):
        print(ch, reg, n)
    print('total loads', len(rows), 'distinct functions', len({r[5] for r in rows}))
