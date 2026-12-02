"""LF79103P image constants, FA20Sum16 checksum and marker checks.

All functions take bytes-like data and never write to disk. The checksum rule here is a
re-implementation of Jengacat's FA20Sum16 plug-in for this one image; the firmware's own boot
check (0x000C54) has not yet been proved to use the same rule (harness workstream).
"""
from __future__ import annotations

import hashlib
import struct

IMAGE_SIZE = 0x200000  # 2,097,152 bytes, flash at base 0
STOCK_SHA256 = "815a18b51a38e90e8af8c1dabbf6cfeeb3e989ffe5c566f4bb68e7b95b9d9dab"
STOCK_FILENAME = "2017_WRX_FA20DIT_6MTread_image.bin"

SUM_START = 0x6000          # first word in the sum
SUM_END = 0x200000          # exclusive; last word summed is 0x1FFFFE
SUM_TARGET = 0x5AA5
CORRECTION_ADDR = 0x1FFFFE  # correction word, included in the sum
STOCK_CORRECTION = 0xDE0B

MARKER_6000 = (0x6000, 0x5555)
MARKER_1FFFF2 = (0x1FFFF2, 0xAAAA)
MIRROR_PAIR = (0x006C, 0x6010)  # word at 0x006C must equal word at 0x6010
# Expected-sum words read by the application background check (upstream checksum.py documents this
# for LF75404S / LF75300H; both are 0x5AA5 in stock LF79103P, but the LF79103P check site is not yet
# located). Asserted as markers so an edit can never change them.
APP_SUM_WORDS = ((0x1FFFE0, 0x5AA5), (0x1FFFE2, 0x5AA5))
ID_ADDR = 0x37C51
ID_STRING = b"LF79103P"

# Byte ranges [start, end) that an edit may never declare. The correction word is written
# only by the checksum step, never by an edit.
PROTECTED_RANGES = (
    (0x000000, 0x006000, "boot / code below the checksummed region"),
    (0x006000, 0x006012, "0x5555 marker and 0x6010 mirror word"),
    (0x1FFFE0, 0x200000, "expected-sum words, 0xAAAA marker and FA20Sum16 correction word"),
    (ID_ADDR, ID_ADDR + len(ID_STRING), "ROM ID string"),
)


class PipelineAbort(Exception):
    """Raised for every hard failure. Nothing is written when this is raised."""


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def u16(data, addr: int) -> int:
    return struct.unpack_from(">H", data, addr)[0]


def fa20sum16(data) -> int:
    """Big-endian 16-bit word sum over 0x6000..0x1FFFFF, modulo 0x10000."""
    if len(data) != IMAGE_SIZE:
        raise PipelineAbort(f"image size {len(data)} != {IMAGE_SIZE}")
    n = (SUM_END - SUM_START) // 2
    words = struct.unpack_from(f">{n}H", data, SUM_START)
    return sum(words) & 0xFFFF


def correction_word(data) -> int:
    """Correction word that makes fa20sum16() == 0x5AA5, given every other word in data."""
    rest = (fa20sum16(data) - u16(data, CORRECTION_ADDR)) & 0xFFFF
    return (SUM_TARGET - rest) & 0xFFFF


def check_markers(data) -> dict:
    """Return a dict of marker results. Does not raise; see assert_markers()."""
    res = {"size": {"ok": len(data) == IMAGE_SIZE, "value": len(data), "expected": IMAGE_SIZE}}
    if len(data) != IMAGE_SIZE:
        return res
    named = [("marker_0x6000", MARKER_6000), ("marker_0x1FFFF2", MARKER_1FFFF2)]
    named += [(f"app_sum_word_0x{a:06X}", (a, w)) for a, w in APP_SUM_WORDS]
    for name, (addr, want) in named:
        got = u16(data, addr)
        res[name] = {"ok": got == want, "value": f"0x{got:04X}", "expected": f"0x{want:04X}"}
    a, b = MIRROR_PAIR
    wa, wb = u16(data, a), u16(data, b)
    res["mirror_0x006C_eq_0x6010"] = {"ok": wa == wb, "value": f"0x{wa:04X}/0x{wb:04X}"}
    rid = bytes(data[ID_ADDR:ID_ADDR + len(ID_STRING)])
    res["id_string"] = {"ok": rid == ID_STRING, "value": rid.decode("latin-1"),
                        "expected": ID_STRING.decode()}
    return res


def assert_markers(data, stage: str) -> dict:
    """Hard-fail on any marker problem. Markers are never edited to make this pass."""
    res = check_markers(data)
    bad = [k for k, v in res.items() if not v["ok"]]
    if bad:
        raise PipelineAbort(f"[{stage}] marker check failed: " +
                            ", ".join(f"{k}={res[k]}" for k in bad))
    return res


def load_stock(path) -> bytes:
    """Read the stock image read-only and check its hash, size, markers and checksum."""
    with open(path, "rb") as f:
        data = f.read()
    h = sha256(data)
    if h != STOCK_SHA256:
        raise PipelineAbort(f"stock image hash {h} != expected {STOCK_SHA256}; "
                            "the table map is only valid for stock LF79103P")
    assert_markers(data, "stock load")
    if fa20sum16(data) != SUM_TARGET:
        raise PipelineAbort("stock image does not satisfy FA20Sum16")
    return data
