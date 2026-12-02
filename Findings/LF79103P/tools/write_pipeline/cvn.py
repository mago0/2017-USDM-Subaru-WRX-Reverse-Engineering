"""Static model of the values LF79103P computes over its own flash at start-up (CVN and CRC-16).

Read from the firmware (Capstone, single tool; see ../../CVN_NOTE.md). None of these values is stored
in the image or compared against a stored value, so the write pipeline never edits anything for them;
it only reports how an edit changes them. In particular the OBD mode 09 CVN changes with any edit in
0x10000-0x1FFFDF.

  FUN 0x78C0C (once; guard FFF88B7D bit7), entered through the pointer at 0x1E0920:
    crc16()       -> FFF8065A   bsr 0x78C66
    derived()     -> FFF8065C / FFF80280   bsr 0x78CCE
    cvn_half(0x10000, 0x64F30) -> FFF806D0   bsr 0x78D42
    cvn_half(0x64F30, 0x1FFFE0) -> FFF806D2  bsr 0x78D42
    FFF806D0 << 16 + FFF806D2 -> FFF892E4; FFF8065E bit0 = valid
  Mode 09 InfoType 06 (0xBDB1C): response 06 01 <FFF806D0 hi lo> <FFF806D2 hi lo> when FFF8065E bit0.
"""
from __future__ import annotations

import struct

CVN_SPLIT = 0x64F30          # literal at 0x78E4C
CVN_START = 0x10000          # literal at 0x78E50
CVN_END = 0x1FFFE0           # literal at 0x78E58 (exclusive)
CRC_START, CRC_END = 0x6014, 0x1FFFF2          # literals at 0x78E68 / 0x78E6C (end exclusive)
CRC_SKIP = (0x6080, 0x6080 + 34)               # literal 0x78E70, `add #34` at 0x78C88
CRC_POLY = 0x1021                              # movi20 #4129 at 0x78C7A


def _rotl16(v: int) -> int:
    v &= 0xFFFF
    return ((v << 1) | (v >> 15)) & 0xFFFF


def cvn_half(data, start: int, end: int) -> int:
    """0x78D42: acc = rotl1(w[start]); for each later word w < end: acc = rotl1(w + acc)."""
    n = (end - start) // 2
    words = struct.unpack_from(f">{n}H", data, start)
    acc = _rotl16(words[0])
    for w in words[1:]:
        acc = _rotl16(w + acc)
    return acc


def cvn(data) -> int:
    """32-bit CVN as served by mode 09 InfoType 06 (and stored in RAM at FFF892E4)."""
    return (cvn_half(data, CVN_START, CVN_SPLIT) << 16) | cvn_half(data, CVN_SPLIT, CVN_END)


def _crc_table() -> list[int]:
    t = []
    for i in range(256):
        c = i << 8
        for _ in range(8):
            c = ((c << 1) ^ CRC_POLY) & 0xFFFF if c & 0x8000 else (c << 1) & 0xFFFF
        t.append(c)
    return t


_TABLE = _crc_table()


def crc16_bitwise(data, start: int = CRC_START, end: int = CRC_END) -> int:
    """Bit-by-bit form, as the firmware loop at 0x78C98 does it (reference for the table form)."""
    crc = 0
    for a in range(start, end):
        if CRC_SKIP[0] <= a < CRC_SKIP[1]:
            continue
        x = data[a] << 8
        for _ in range(8):
            crc = ((crc << 1) ^ CRC_POLY) if (x ^ crc) & 0x8000 else (crc << 1)
            crc &= 0xFFFF
            x <<= 1
    return crc


def crc16(data) -> int:
    """0x78C66: CRC-16, poly 0x1021, init 0, MSB first, no final XOR, over 0x6014..0x1FFFF1
    without 0x6080..0x60A1. Table-driven; equal to crc16_bitwise()."""
    crc, t = 0, _TABLE
    for seg in (data[CRC_START:CRC_SKIP[0]], data[CRC_SKIP[1]:CRC_END]):
        for byte in seg:
            crc = ((crc << 8) & 0xFFFF) ^ t[(crc >> 8) ^ byte]
    return crc


def derived(crc: int) -> tuple[int, int]:
    """0x78CCE: d = rotl1(crc) ^ crc (-> FFF8065C); 32-bit word interleaving the bits of crc and d,
    MSB first, crc bit first (-> FFF80280). Purpose unknown; no reader found by literal search."""
    d = _rotl16(crc) ^ crc
    out = 0
    for i in range(15, -1, -1):
        out = (out << 1) | ((crc >> i) & 1)
        out = (out << 1) | ((d >> i) & 1)
    return d, out


def summary(data) -> dict:
    c = crc16(data)
    d, w = derived(c)
    hi = cvn_half(data, CVN_START, CVN_SPLIT)
    lo = cvn_half(data, CVN_SPLIT, CVN_END)
    return {"cvn": f"0x{(hi << 16) | lo:08X}", "cvn_hi_0x10000_0x64F30": f"0x{hi:04X}",
            "cvn_lo_0x64F30_0x1FFFE0": f"0x{lo:04X}", "crc16": f"0x{c:04X}",
            "crc_derived_FFF8065C": f"0x{d:04X}", "crc_derived_FFF80280": f"0x{w:08X}"}
