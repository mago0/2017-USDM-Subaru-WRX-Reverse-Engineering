# SPDX-License-Identifier: 0BSD
# Permission to use, copy, modify, and/or distribute this software for any
# purpose with or without fee is hereby granted.
#
# THE SOFTWARE IS PROVIDED "AS IS" AND THE AUTHOR DISCLAIMS ALL WARRANTIES WITH
# REGARD TO THIS SOFTWARE INCLUDING ALL IMPLIED WARRANTIES OF MERCHANTABILITY
# AND FITNESS. IN NO EVENT SHALL THE AUTHOR BE LIABLE FOR ANY SPECIAL, DIRECT,
# INDIRECT, OR CONSEQUENTIAL DAMAGES OR ANY DAMAGES WHATSOEVER RESULTING FROM
# LOSS OF USE, DATA OR PROFITS, WHETHER IN AN ACTION OF CONTRACT, NEGLIGENCE OR
# OTHER TORTIOUS ACTION, ARISING OUT OF OR IN CONNECTION WITH THE USE OR
# PERFORMANCE OF THIS SOFTWARE.
"""Strict, read-only LF79103P stock-read gate; no repair, output or transport API.

Uses this project's established FA20Sum16 profile and stock markers, not an
assertion that every OEM boot-time integrity check or recovery path is proved.
"""
from __future__ import annotations

import sys
sys.dont_write_bytecode = True

import argparse
import hashlib
import struct
import os
from pathlib import Path
import stat

IMAGE_SIZE = 0x200000
STOCK_SHA256 = "815a18b51a38e90e8af8c1dabbf6cfeeb3e989ffe5c566f4bb68e7b95b9d9dab"
ID_ADDR = 0x37C51
ID_STRING = b"LF79103P"
SUM_START = 0x6000
SUM_TARGET = 0x5AA5
CORRECTION_ADDR = 0x1FFFFE
STOCK_CORRECTION = 0xDE0B
MIRROR_PAIR = (0x006C, 0x6010)
FIXED_WORDS = ((0x6000, 0x5555), (0x1FFFF2, 0xAAAA),
               (0x1FFFE0, 0x5AA5), (0x1FFFE2, 0x5AA5))


def _u16(data: bytes, address: int) -> int:
    return struct.unpack_from(">H", data, address)[0]


def _marker_checks(data: bytes) -> dict:
    checks = {}
    for address, expected in FIXED_WORDS:
        value = _u16(data, address)
        checks[f"word_0x{address:06X}"] = {
            "ok": value == expected, "value": f"0x{value:04X}", "expected": f"0x{expected:04X}"}
    left, right = (_u16(data, a) for a in MIRROR_PAIR)
    checks["mirror_0x006C_eq_0x6010"] = {
        "ok": left == right, "value": f"0x{left:04X}/0x{right:04X}", "expected": "matching words"}
    identity = data[ID_ADDR:ID_ADDR + len(ID_STRING)]
    checks["id_string"] = {"ok": identity == ID_STRING, "value": identity,
                           "expected": ID_STRING}
    return checks


def _invalid_size(actual: int) -> dict:
    checks = {"size": {"ok": False, "value": actual, "expected": IMAGE_SIZE}}
    for name, expected in [("sha256", STOCK_SHA256), ("id_string", ID_STRING.decode()),
                           ("markers", "stock markers"), ("FA20Sum16", f"0x{SUM_TARGET:04X}")]:
        checks[name] = {"ok": False, "value": "not evaluated: invalid image size", "expected": expected}
    return checks


def verify_bytes(data: bytes) -> dict:
    """Inspect one immutable snapshot. A valid checksum never overrides a hash failure."""
    if len(data) != IMAGE_SIZE:
        return _invalid_size(len(data))
    markers = _marker_checks(data)
    size = {"ok": True, "value": len(data), "expected": IMAGE_SIZE}
    for address in MIRROR_PAIR:
        value = _u16(data, address)
        markers[f"stock_word_0x{address:06X}"] = {
            "ok": value == 0x0504, "value": f"0x{value:04X}", "expected": "0x0504"}
    correction = _u16(data, CORRECTION_ADDR)
    markers["stock_correction_word"] = {
        "ok": correction == STOCK_CORRECTION, "value": f"0x{correction:04X}",
        "expected": f"0x{STOCK_CORRECTION:04X}"}
    digest = hashlib.sha256(data).hexdigest()
    checksum = sum(word[0] for word in struct.iter_unpack(">H", data[SUM_START:])) & 0xFFFF
    return {
        "size": size,
        "sha256": {"ok": digest == STOCK_SHA256, "value": digest, "expected": STOCK_SHA256},
        **markers,
        "markers": {"ok": all(v["ok"] for v in markers.values()),
                    "value": "fixed stock ID, marker, mirror and correction words", "expected": "stock markers"},
        "FA20Sum16": {"ok": checksum == SUM_TARGET, "value": f"0x{checksum:04X}",
                      "expected": f"0x{SUM_TARGET:04X}"},
    }


def verify_file(path: Path) -> dict:
    """Read a regular dump only, in read-only mode, bounded to 2 MiB plus one byte.

    Reject links/special files before opening; repeat the regular-file check on
    the descriptor. Nonblocking avoids waiting on FIFOs; no-follow refuses links.
    """
    if not stat.S_ISREG(path.lstat().st_mode):
        raise ValueError("input must be a regular dump file, not a link or special file")
    flags = os.O_RDONLY | getattr(os, "O_NONBLOCK", 0) | getattr(os, "O_NOFOLLOW", 0)
    fd = os.open(path, flags)
    with os.fdopen(fd, "rb") as source:
        info = os.fstat(source.fileno())
        if not stat.S_ISREG(info.st_mode):
            raise ValueError("input must be a regular dump file")
        if info.st_size != IMAGE_SIZE:
            return _invalid_size(info.st_size)
        data = source.read(IMAGE_SIZE + 1)
    return verify_bytes(data)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Read-only strict LF79103P stock-read gate (not flash authorization)")
    parser.add_argument("image", type=Path, help="regular 2 MiB read-dump file; no output or repair options")
    args = parser.parse_args(argv)
    print("OFFLINE_STOCK_READ_CHECK_ONLY / NOT_FLASH_AUTHORIZATION")
    try:
        checks = verify_file(args.image)
    except (OSError, ValueError) as exc:
        print(f"FAIL input: {str(exc)!r}")
        print("RESULT: FAIL")
        return 2
    for name, check in checks.items():
        status = "PASS" if check["ok"] else "FAIL"
        # repr escapes untrusted ID bytes rather than emitting terminal controls.
        print(f"{status} {name}: {check['value']!r} (expected {check.get('expected', 'matching words')!r})")
    passed = all(check["ok"] for check in checks.values())
    print("RESULT: PASS" if passed else "RESULT: FAIL")
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
