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
"""Offline strict stock-read gate. Mutate only temporary copies, never the ROM."""
from __future__ import annotations

import hashlib
import os
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
import unittest

sys.dont_write_bytecode = True
COMPONENT = Path(__file__).resolve().parents[1]
ROOT = COMPONENT.parents[3]
STOCK_SHA256 = "815a18b51a38e90e8af8c1dabbf6cfeeb3e989ffe5c566f4bb68e7b95b9d9dab"
CORRECTION_ADDR = 0x1FFFFE
ID_ADDR = 0x37C51
MIRROR_PAIR = (0x006C, 0x6010)


def corrected_word(data):
    # Independent fixture oracle; write the resulting word to temporary mutants only.
    total = sum(struct.unpack_from(">H", data, a)[0] for a in range(0x6000, 0x200000, 2)) & 0xFFFF
    current = struct.unpack_from(">H", data, CORRECTION_ADDR)[0]
    return (current + 0x5AA5 - total) & 0xFFFF

SCRIPT = COMPONENT / "verify_read.py"
STOCK = ROOT / "2017_WRX_FA20DIT_6MTread_image.bin"


class VerifyReadTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.original = STOCK.read_bytes()
        cls.original_stat = STOCK.stat()
        assert hashlib.sha256(cls.original).hexdigest() == STOCK_SHA256

    @classmethod
    def tearDownClass(cls):
        assert hashlib.sha256(STOCK.read_bytes()).hexdigest() == STOCK_SHA256
        assert STOCK.stat().st_mtime_ns == cls.original_stat.st_mtime_ns

    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="wrx-read-verification-")
        self.addCleanup(self.temp.cleanup)
        self.directory = Path(self.temp.name)
        self.candidate = self.directory / "read.bin"

    def invoke(self, data=None, *, path=None, extra=(), audited=False):
        if data is not None:
            self.candidate.write_bytes(data)
        target = path or self.candidate
        before = {p.name: p.read_bytes() for p in self.directory.iterdir() if p.is_file() and not p.is_symlink()}
        command = [sys.executable, "-B", str(SCRIPT), str(target), *extra]
        if audited:
            bootstrap = '''import os,runpy,sys
script=sys.argv.pop(1)
sys.path.insert(0,os.path.dirname(script))
def audit(event,args):
    if event == "open" and args[2] & (os.O_WRONLY|os.O_RDWR|os.O_CREAT|os.O_TRUNC|os.O_APPEND):
        raise AssertionError("write-capable open refused")
    if event in {"os.remove","os.rename","os.mkdir","os.rmdir","subprocess.Popen","socket.__new__"}:
        raise AssertionError("side effect refused: "+event)
sys.addaudithook(audit)
runpy.run_path(script,run_name="__main__")
'''
            command = [sys.executable, "-B", "-c", bootstrap, str(SCRIPT), str(target), *extra]
        result = subprocess.run(command, capture_output=True, text=True, timeout=20)
        after = {p.name: p.read_bytes() for p in self.directory.iterdir() if p.is_file() and not p.is_symlink()}
        self.assertEqual(before, after, "verifier changed an input or created a file")
        self.assertNotIn("Traceback", result.stderr)
        return result

    def check_status(self, result, key, good):
        prefix = ("PASS " if good else "FAIL ") + key + ":"
        self.assertTrue(any(line.startswith(prefix) for line in result.stdout.splitlines()), result.stdout + result.stderr)

    def rejected(self, data):
        result = self.invoke(data)
        self.assertEqual(result.returncode, 1, result.stdout + result.stderr)
        self.assertIn("RESULT: FAIL", result.stdout)
        return result

    def test_stock_copy_passes_all_checks(self):
        result = self.invoke(self.original)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        for key in ["size", "sha256", "id_string", "markers", "FA20Sum16"]:
            self.check_status(result, key, True)
        self.assertNotIn("FAIL ", result.stdout)
        self.assertIn("NOT_FLASH_AUTHORIZATION", result.stdout)
        self.assertIn("RESULT: PASS", result.stdout)

    def test_short_copy_fails(self):
        self.check_status(self.rejected(self.original[:-1]), "size", False)

    def test_long_copy_fails(self):
        self.check_status(self.rejected(self.original + b"\0"), "size", False)

    def test_empty_copy_reports_every_core_check(self):
        result = self.rejected(b"")
        for key in ["size", "sha256", "id_string", "markers", "FA20Sum16"]:
            self.check_status(result, key, False)

    def test_flipped_byte_in_sum_fails_checksum(self):
        data = bytearray(self.original); data[0x80000] ^= 1
        result = self.rejected(data)
        self.check_status(result, "sha256", False)
        self.check_status(result, "FA20Sum16", False)

    def test_flipped_boot_byte_requires_exact_hash(self):
        data = bytearray(self.original); data[0x100] ^= 1
        result = self.rejected(data)
        self.check_status(result, "sha256", False)
        self.check_status(result, "FA20Sum16", True)
        self.check_status(result, "markers", True)

    def test_bad_correction_word_fails_checksum(self):
        data = bytearray(self.original); data[CORRECTION_ADDR] ^= 1
        self.check_status(self.rejected(data), "FA20Sum16", False)

    def test_wrong_id_fails_even_with_repaired_checksum(self):
        data = bytearray(self.original); data[ID_ADDR:ID_ADDR + 8] = b"LF00000X"
        struct.pack_into(">H", data, CORRECTION_ADDR, corrected_word(data))
        result = self.rejected(data)
        self.check_status(result, "id_string", False)
        self.check_status(result, "FA20Sum16", True)

    def test_checksum_correct_modified_copy_still_fails_hash(self):
        data = bytearray(self.original); data[0x80000] ^= 1
        struct.pack_into(">H", data, CORRECTION_ADDR, corrected_word(data))
        result = self.rejected(data)
        self.check_status(result, "sha256", False)
        self.check_status(result, "FA20Sum16", True)

    def test_every_fixed_marker_is_checked(self):
        for address in [0x6000, 0x1FFFF2, 0x1FFFE0, 0x1FFFE2]:
            with self.subTest(address=address):
                data = bytearray(self.original); data[address] ^= 1
                self.check_status(self.rejected(data), "markers", False)

    def test_matching_but_wrong_mirror_words_are_rejected(self):
        data = bytearray(self.original)
        for address in MIRROR_PAIR:
            struct.pack_into(">H", data, address, 0x0505)
        struct.pack_into(">H", data, CORRECTION_ADDR, corrected_word(data))
        self.check_status(self.rejected(data), "markers", False)

    def test_untrusted_id_is_escaped_in_report(self):
        data = bytearray(self.original); data[ID_ADDR:ID_ADDR + 8] = b"\x1b[2J\nBAD"
        result = self.rejected(data)
        self.assertNotIn("\x1b", result.stdout)
        self.check_status(result, "id_string", False)

    def test_missing_file_is_input_failure(self):
        result = self.invoke()
        self.assertEqual(result.returncode, 2)
        self.check_status(result, "input", False)

    def test_directory_is_input_failure(self):
        result = self.invoke(path=self.directory)
        self.assertEqual(result.returncode, 2)
        self.check_status(result, "input", False)

    def test_symlink_is_refused(self):
        link = self.directory / "link.bin"
        self.candidate.write_bytes(self.original); link.symlink_to(self.candidate)
        result = self.invoke(path=link)
        self.assertEqual(result.returncode, 2)
        self.check_status(result, "input", False)

    def test_fifo_is_refused_without_reading(self):
        fifo = self.directory / "fifo"; os.mkfifo(fifo)
        result = self.invoke(path=fifo)
        self.assertEqual(result.returncode, 2)
        self.check_status(result, "input", False)

    def test_no_output_or_repair_options(self):
        for args in [("--output", str(self.directory / "out.bin")), ("--fix",)]:
            with self.subTest(args=args):
                self.assertEqual(self.invoke(self.original, extra=args).returncode, 2)

    def test_audit_denies_all_write_and_transport_side_effects(self):
        result = self.invoke(self.original, audited=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.check_status(result, "sha256", True)


if __name__ == "__main__":
    unittest.main(verbosity=2)
