#!/usr/bin/env python3
"""CLI regression tests for SH-2A return reachability using synthetic images."""
import csv
import os
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
import unittest

sys.dont_write_bytecode = True
FLOW_REACH = Path(__file__).with_name('flow_reach.py')


class ReturnReachabilityTests(unittest.TestCase):
    def walk(self, words, targets):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            image = root / 'synthetic.bin'
            image.write_bytes(b''.join(struct.pack('>H', word) for word in words))
            pairs = root / 'pairs.csv'
            with pairs.open('w', newline='') as stream:
                writer = csv.writer(stream)
                writer.writerow(['entry', 'containing_function'])
                writer.writerows((hex(target), '0x0') for target in targets)
            output = root / 'reach.csv'
            subprocess.run(
                [sys.executable, str(FLOW_REACH), str(pairs), str(output)],
                env={**os.environ, 'ROM': str(image), 'PYTHONDONTWRITEBYTECODE': '1'},
                check=True, capture_output=True, text=True,
            )
            with output.open(newline='') as stream:
                return {int(row['entry'], 16): row for row in csv.DictReader(stream)}

    def test_rtv_n_every_register_stops_without_a_delay_slot(self):
        for register in range(16):
            with self.subTest(register=register):
                # RTV/N Rm; NOP; RTS; NOP. Only the first word is reachable.
                rows = self.walk([0x007B | register << 8, 0x0009, 0x000B, 0x0009], [0, 2, 4, 6])
                self.assertEqual(rows[0]['reached'], 'yes')
                self.assertEqual(rows[0]['decoded'], '1')
                for address in (2, 4, 6):
                    self.assertEqual(rows[address]['reached'], 'no')

    def test_rtv_n_after_normal_instruction_is_reachable_but_stops(self):
        rows = self.walk([0x0009, 0x037B, 0x0009, 0x000B, 0x0009], [2, 4])
        self.assertEqual(rows[2]['reached'], 'yes')
        self.assertEqual(rows[2]['from'], '0x0')
        self.assertEqual(rows[2]['decoded'], '2')
        self.assertEqual(rows[4]['reached'], 'no')

    def test_rts_keeps_its_delay_slot_and_stops_after_it(self):
        rows = self.walk([0x000B, 0x0009, 0x0009], [2, 4])
        self.assertEqual(rows[2]['reached'], 'yes')
        self.assertEqual(rows[2]['from'], '0x0')
        self.assertEqual(rows[2]['decoded'], '2')
        self.assertEqual(rows[4]['reached'], 'no')

    def test_rts_n_stops_without_a_delay_slot(self):
        rows = self.walk([0x006B, 0x0009, 0x000B, 0x0009], [0, 2])
        self.assertEqual(rows[0]['reached'], 'yes')
        self.assertEqual(rows[0]['decoded'], '1')
        self.assertEqual(rows[2]['reached'], 'no')

    def test_nonreturn_with_same_low_byte_still_falls_through(self):
        # MOV.L R7,@(44,R0) is not RTV/N despite its low byte being 0x7B.
        rows = self.walk([0x107B, 0x000B, 0x0009, 0x0009], [2, 4, 6])
        self.assertEqual(rows[2]['reached'], 'yes')
        self.assertEqual(rows[2]['from'], '0x0')
        self.assertEqual(rows[4]['reached'], 'yes')
        self.assertEqual(rows[4]['from'], '0x2')
        self.assertEqual(rows[4]['decoded'], '3')
        self.assertEqual(rows[6]['reached'], 'no')


if __name__ == '__main__':
    unittest.main()
