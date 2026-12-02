"""Tests for the LF79103P write pipeline. Plain asserts; pytest can also collect them.

Run: Findings/LF79103P/tools/write_pipeline/run_tests.sh   (or python3 this_file.py)
Every test works on an in-memory copy or writes under build/; the stock file is hash-checked
before and after the whole run.
"""
from __future__ import annotations

import json
import shutil
import sys
import tempfile
import traceback
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))  # .../tools

from write_pipeline import image as im  # noqa: E402
from write_pipeline.cli import main as cli_main  # noqa: E402
from write_pipeline.output import (BUILD_DIR, DEFAULT_STOCK, DEFAULT_TABLE_MAP, LABEL_TOKEN,  # noqa: E402
                                   check_output_path)
from write_pipeline.pipeline import EDIT_SCHEMA, LABEL, run, static_guard  # noqa: E402
from write_pipeline.resolver import (MISMATCH, POLICY_REQUIRE_VERIFIED, UNRESOLVED,  # noqa: E402
                                     VERIFIED, Verdict)
from write_pipeline.tablemap import TableEntry, TableMap  # noqa: E402

# Harmless test edit: a 1-cell catalyst-heating time limit, 10.00 s -> 10.01 s (raw 1000 -> 1001).
# Used only in memory or under build/; never for flashing.
TEST_TABLE = "Catalyst Heating Maximum Time"
TEST_ADDR = 0x31DD4

_STOCK = None
_TMAP = None


def stock() -> bytes:
    global _STOCK
    if _STOCK is None:
        _STOCK = im.load_stock(DEFAULT_STOCK)
    return _STOCK


def tmap() -> TableMap:
    global _TMAP
    if _TMAP is None:
        _TMAP = TableMap(DEFAULT_TABLE_MAP)
    return _TMAP


def edits(*items, description="test") -> dict:
    return {"schema": EDIT_SCHEMA, "description": description, "edits": list(items)}


def expect_abort(fn, *needles):
    try:
        fn()
    except im.PipelineAbort as e:
        msg = str(e)
        for n in needles:
            assert n in msg, f"abort message {msg!r} lacks {n!r}"
        return msg
    raise AssertionError("expected PipelineAbort, got success")


# --- checksum and markers ------------------------------------------------------------

def test_stock_checksum_and_markers():
    s = stock()
    assert len(s) == im.IMAGE_SIZE
    assert im.fa20sum16(s) == 0x5AA5
    assert im.u16(s, im.CORRECTION_ADDR) == im.STOCK_CORRECTION
    assert im.correction_word(s) == im.STOCK_CORRECTION  # round-trip of the stock word
    assert all(v["ok"] for v in im.check_markers(s).values())


def test_correction_word_any_value():
    buf = bytearray(stock())
    buf[im.CORRECTION_ADDR:im.CORRECTION_ADDR + 2] = b"\x00\x00"
    buf[0x40000] ^= 0xFF
    w = im.correction_word(buf)
    buf[im.CORRECTION_ADDR:im.CORRECTION_ADDR + 2] = w.to_bytes(2, "big")
    assert im.fa20sum16(buf) == 0x5AA5


# --- pipeline happy paths ------------------------------------------------------------

def test_no_edit_is_byte_identical():
    r = run(stock(), edits(), tmap())
    assert r.output == stock()
    assert r.report["identical_to_stock"] and r.report["changed_bytes"] == 0
    assert r.report["checksum"]["new_word"] == "0xDE0B"
    assert r.report["label"] == LABEL


def test_stock_value_rewrite_is_byte_identical():
    """Writing every cell's own stock value back (eng units, full table) changes nothing."""
    e = tmap().by_name["Manifold Model Falling-MAP Initial Duration"]
    vals = [e.to_eng(v) for v in e.read_raw(stock())]
    r = run(stock(), edits({"table": e.name, "values": vals}), tmap())
    assert r.output == stock()


def test_one_cell_edit_changes_cell_and_correction_only():
    r = run(stock(), edits({"table": TEST_TABLE, "address": hex(TEST_ADDR), "value": 10.01}), tmap())
    out = r.output
    diff = [i for i in range(len(out)) if out[i] != stock()[i]]
    allowed = set(range(TEST_ADDR, TEST_ADDR + 2)) | {im.CORRECTION_ADDR, im.CORRECTION_ADDR + 1}
    assert diff and set(diff) <= allowed, [hex(d) for d in diff]
    assert any(TEST_ADDR <= d < TEST_ADDR + 2 for d in diff)
    assert im.u16(out, TEST_ADDR) == 1001
    assert im.fa20sum16(out) == 0x5AA5
    assert all(v["ok"] for v in im.check_markers(out).values())
    cell = r.report["edits"][0]["cells"][0]
    assert cell["old_raw"] == 1000 and cell["new_raw"] == 1001
    assert abs(cell["rounding_error_eng"]) < 1e-9


def test_raw_units_edit():
    r = run(stock(), edits({"table": TEST_TABLE, "units": "raw", "value": 1002}), tmap())
    assert im.u16(r.output, TEST_ADDR) == 1002 and im.fa20sum16(r.output) == 0x5AA5


def test_cells_edit_in_3d_table():
    e = tmap().by_name["Manifold Model Falling-MAP Initial Duration"]
    r = run(stock(), edits({"table": e.name, "units": "raw", "cells": {"5": 8}}), tmap())
    assert r.output[e.address + 5] == 8
    assert r.report["changed_bytes"] in (2, 3)  # 1 cal byte + 1 or 2 correction-word bytes


def test_scaling_round_trip_every_editable_table():
    """For each editable table, eng(stock raw) maps back to the same raw (cell 0)."""
    checked = skipped = 0
    for e in tmap().entries:
        if e.editable_reason():
            continue
        static_ok = True
        try:
            static_guard(e)
        except im.PipelineAbort:
            static_ok = False
        if not static_ok:
            continue
        raw = e.read_raw(stock())[0]
        try:
            eng = e.to_eng(raw)
        except im.PipelineAbort as ex:
            assert "undefined" in str(ex), (e.name, str(ex))
            skipped += 1
            continue
        try:
            back, err = e.to_raw(eng)
        except im.PipelineAbort as ex:
            assert "not strictly monotonic" in str(ex), (e.name, str(ex))
            skipped += 1
            continue
        assert back == raw, (e.name, raw, back)
        checked += 1
    assert checked > 1500, checked
    print(f"    scaling round-trip: {checked} tables ok, {skipped} non-monotonic or undefined at stock raw")


def test_nonlinear_scaling():
    e = TableEntry("t", "", "1D", "uint8", 0x31DD4, 0, 0, "3763.2/(256+x)", "u", "", "", "big", {})
    for raw in (0, 1, 100, 255):
        assert e.to_raw(e.to_eng(raw))[0] == raw


def test_unsafe_scaling_refused():
    for expr in ("__import__('os')", "x**2", "y+1", "x if x else 1", "abs(x)"):
        e = TableEntry("t", "", "1D", "uint8", 0x31DD4, 0, 0, expr, "u", "", "", "big", {})
        expect_abort(lambda: e.to_eng(1))


# --- bit-level layouts (v1.1) ---------------------------------------------------------
# These edits run in memory only. EGR Enable is a Tier 1 item (FLASH_DANGER_RANKING.md); the test
# proves the pipeline mechanics, not that the edit is safe to flash.

EGR_ENABLE = "EGR Enable"            # BitwiseSwitch 0x37C0A bit 5
FROM_INPUT_PORT = "Transmission Coding: From Input Port"  # same byte, bit 6
DTC_P000A = "(P000A) Intake Camshaft Position Slow Response (Bank 1)"


def test_bitwise_switch_clears_one_bit():
    e = tmap().by_name[EGR_ENABLE]
    assert e.layout == "bitwise" and e.bit_position == 5 and e.address == 0x37C0A
    assert stock()[0x37C0A] == 0x20 and e.read_raw(stock()) == [1]
    r = run(stock(), edits({"table": EGR_ENABLE, "units": "raw", "value": 0}), tmap())
    assert r.output[0x37C0A] == 0x00
    diff = [i for i in range(0, im.IMAGE_SIZE) if r.output[i] != stock()[i]]
    assert set(diff) <= {0x37C0A, im.CORRECTION_ADDR, im.CORRECTION_ADDR + 1}, [hex(d) for d in diff]
    assert im.fa20sum16(r.output) == 0x5AA5
    assert r.report["changed_ranges"][0]["owners"] == [EGR_ENABLE]


def test_bit_whitelist_rejects_neighbor_bit():
    def poke(buf):
        buf[0x37C0A] ^= 0x40  # bit 6 (From Input Port) is not declared
    expect_abort(lambda: run(stock(), edits({"table": EGR_ENABLE, "units": "raw", "value": 0}), tmap(),
                             _mutate=poke), "outside the whitelist", "0x037C0A")


def test_disjoint_bits_in_one_byte_allowed_same_bits_refused():
    r = run(stock(), edits({"table": EGR_ENABLE, "units": "raw", "value": 0},
                           {"table": FROM_INPUT_PORT, "units": "raw", "value": 0}), tmap())
    assert r.output[0x37C0A] == 0x00  # from-input-port was already clear
    expect_abort(lambda: run(stock(), edits({"table": EGR_ENABLE, "units": "raw", "value": 0},
                                            {"table": EGR_ENABLE, "units": "raw", "value": 1}), tmap()),
                 "overlap an earlier edit")


def test_bitwise_value_range():
    expect_abort(lambda: run(stock(), edits({"table": EGR_ENABLE, "units": "raw", "value": 2}), tmap()),
                 "not clamped")


def test_dtc_pair_layout():
    e = tmap().by_name[DTC_P000A]
    assert e.layout == "dtcpair" and e.field_mask == 0x01
    assert e.cell_addr(0) == 0x4CAC4 and e.cell_addr(1) == 0x4CAC4 + 0x16880
    for t in tmap().entries:  # every skipCells table: enable bitmap + fail-safe bitmap
        if t.layout == "dtcpair":
            assert t.editable_reason() is None, (t.name, t.editable_reason())
            assert 0x4CA70 <= t.cell_addr(0) < 0x4CA70 + 103, t.name
            assert t.cell_addr(1) - t.cell_addr(0) == 0x16880, t.name


def test_dtc_pair_edit_touches_one_bit_per_cell():
    e = tmap().by_name[DTC_P000A]
    old = e.read_raw(stock())
    new = [1 - v for v in old]
    r = run(stock(), edits({"table": DTC_P000A, "units": "raw", "values": new}), tmap())
    assert e.read_raw(r.output) == new
    for a in (e.cell_addr(0), e.cell_addr(1)):
        assert r.output[a] ^ stock()[a] == 0x01, hex(a)
    diff = {i for i in range(im.IMAGE_SIZE) if r.output[i] != stock()[i]}
    assert diff <= {e.cell_addr(0), e.cell_addr(1), im.CORRECTION_ADDR, im.CORRECTION_ADDR + 1}
    assert im.fa20sum16(r.output) == 0x5AA5


# --- aborts --------------------------------------------------------------------------

def test_out_of_whitelist_change_aborts():
    def poke(buf):
        buf[0x40000] ^= 0x01
    expect_abort(lambda: run(stock(), edits({"table": TEST_TABLE, "value": 10.01}), tmap(),
                             _mutate=poke), "outside the whitelist", "0x040000")


def test_out_of_whitelist_neighbor_byte_aborts():
    def poke(buf):
        buf[TEST_ADDR + 2] ^= 0x01  # first byte after the declared range
    expect_abort(lambda: run(stock(), edits({"table": TEST_TABLE, "value": 10.01}), tmap(),
                             _mutate=poke), "outside the whitelist")


def test_marker_tampering_aborts():
    for addr in (0x6000, 0x1FFFF2, 0x006C, 0x6010, im.ID_ADDR, 0x1FFFE0, 0x1FFFE3):
        def poke(buf, a=addr):
            buf[a] ^= 0x01
        expect_abort(lambda: run(stock(), edits(), tmap(), _mutate=poke), "marker check failed")


def test_tampered_stock_input_aborts():
    buf = bytearray(stock())
    buf[0x6000] = 0
    expect_abort(lambda: run(bytes(buf), edits(), tmap()), "marker check failed")
    buf = bytearray(stock())
    buf[0x40000] ^= 1
    expect_abort(lambda: run(bytes(buf), edits(), tmap()), "FA20Sum16")


def test_size_change_aborts():
    expect_abort(lambda: run(stock() + b"\xff", edits(), tmap()), "size")


def test_protected_range_refused():
    for addr in (0x5FFE, 0x6010, 0x1FFFDF, 0x1FFFE2, 0x1FFFF0, 0x1FFFFE, im.ID_ADDR - 1):
        e = TableEntry("fake", "", "1D", "uint16", addr, 0, 0, "x", "", "", "", "big", {})
        expect_abort(lambda: static_guard(e), "protected")


def test_out_of_range_value_aborts():
    expect_abort(lambda: run(stock(), edits({"table": TEST_TABLE, "value": 1e9}), tmap()),
                 "outside representable range")
    expect_abort(lambda: run(stock(), edits({"table": TEST_TABLE, "units": "raw", "value": 70000}),
                             tmap()), "not clamped")


def test_bad_edits_abort():
    expect_abort(lambda: run(stock(), {"edits": []}, tmap()), "schema")
    expect_abort(lambda: run(stock(), edits({"table": "No Such Table", "value": 1}), tmap()), "no table")
    expect_abort(lambda: run(stock(), edits({"table": TEST_TABLE, "address": "0x31DD6", "value": 1}),
                             tmap()), "declared address")
    dup = next(e.address for e in tmap().entries
               if sum(1 for o in tmap().entries if o.address == e.address) > 1)
    expect_abort(lambda: run(stock(), edits({"address": hex(dup), "value": 1}), tmap()), "matches")
    fake = TableEntry("fake", "", "3D", "uint8", 0x40000, 3, 1, "x", "", "01", "5", "big", {})
    assert "supported shape" in fake.editable_reason()
    expect_abort(lambda: run(stock(), edits({"table": TEST_TABLE, "value": 10.01},
                                            {"table": TEST_TABLE, "value": 10.02}), tmap()),
                 "overlap an earlier edit")
    expect_abort(lambda: run(stock(), edits({"table": TEST_TABLE, "units": "raw", "value": 1.5}),
                             tmap()), "integer")


# --- resolver hook -------------------------------------------------------------------

class _Fixed:
    name = "fixed-test-resolver"

    def __init__(self, status):
        self.status = status

    def verdict(self, entry):
        return Verdict(self.status, "test", self.name)


def test_resolver_hook():
    ed = edits({"table": TEST_TABLE, "value": 10.01})
    r = run(stock(), ed, tmap())
    assert r.report["edits"][0]["resolver"]["status"] == "NOT_CHECKED"
    expect_abort(lambda: run(stock(), ed, tmap(), resolver=_Fixed(MISMATCH)), "MISMATCH")
    run(stock(), ed, tmap(), resolver=_Fixed(UNRESOLVED))  # warn policy proceeds
    expect_abort(lambda: run(stock(), ed, tmap(), resolver=_Fixed(UNRESOLVED),
                             policy=POLICY_REQUIRE_VERIFIED), "needs VERIFIED")
    run(stock(), ed, tmap(), resolver=_Fixed(VERIFIED), policy=POLICY_REQUIRE_VERIFIED)


# --- output path policy and CLI ------------------------------------------------------

def test_output_path_policy():
    root = DEFAULT_STOCK.parent
    expect_abort(lambda: check_output_path(DEFAULT_STOCK, DEFAULT_STOCK), "repo must be under build/")
    expect_abort(lambda: check_output_path(root / f"x.{LABEL_TOKEN}.bin", DEFAULT_STOCK), "under build/")
    expect_abort(lambda: check_output_path(root / "Findings" / "out.bin", DEFAULT_STOCK), "under build/")
    p = check_output_path(BUILD_DIR / "wp-test" / "x.bin", DEFAULT_STOCK, force=True)
    assert LABEL_TOKEN in p.name and p.parent.name == "wp-test"
    with tempfile.TemporaryDirectory() as d:
        q = check_output_path(Path(d) / "y.bin", DEFAULT_STOCK)
        assert LABEL_TOKEN in q.name


def test_cli_end_to_end():
    outdir = BUILD_DIR / "wp-test"
    shutil.rmtree(outdir, ignore_errors=True)
    outdir.mkdir(parents=True)
    ed = outdir / "edits.json"
    ed.write_text(json.dumps(edits({"table": TEST_TABLE, "value": 10.01}, description="cli test")))
    out = outdir / "cli.bin"
    assert cli_main(["apply", str(ed), "-o", str(out)]) == 0
    img = outdir / f"cli.{LABEL_TOKEN}.bin"
    assert img.exists() and not out.exists()
    rep = json.loads((outdir / (img.name + ".report.json")).read_text())
    assert rep["label"] == LABEL and rep["checksum"]["output_sum"] == "0x5AA5"
    assert rep["output"]["file"] == f"build/wp-test/{img.name}"
    assert '"/' not in json.dumps(rep)  # no absolute (machine-local) paths in the report
    assert cli_main(["verify", str(img)]) == 0
    assert cli_main(["apply", str(ed), "-o", str(out)]) == 2  # exists, no --force
    assert cli_main(["apply", str(ed), "-o", str(out), "--force"]) == 0
    noedit = outdir / "noedit.json"
    noedit.write_text(json.dumps(edits()))
    assert cli_main(["apply", str(noedit), "-o", str(outdir / "noedit.bin")]) == 0
    assert (outdir / f"noedit.{LABEL_TOKEN}.bin").read_bytes() == stock()
    bad = bytearray(img.read_bytes())
    bad[0x1FFFF2] = 0
    (outdir / "bad.bin").write_bytes(bad)
    assert cli_main(["verify", str(outdir / "bad.bin")]) == 1


# --- runner --------------------------------------------------------------------------

def main() -> int:
    h0 = im.sha256(DEFAULT_STOCK.read_bytes())
    assert h0 == im.STOCK_SHA256, f"stock hash before tests: {h0}"
    tests = [(n, f) for n, f in sorted(globals().items()) if n.startswith("test_") and callable(f)]
    fails = 0
    for n, f in tests:
        try:
            f()
            print(f"PASS {n}")
        except Exception:  # noqa: BLE001
            fails += 1
            print(f"FAIL {n}")
            traceback.print_exc()
    h1 = im.sha256(DEFAULT_STOCK.read_bytes())
    ok_hash = h1 == im.STOCK_SHA256
    print(f"{'PASS' if ok_hash else 'FAIL'} stock sha256 unchanged after run ({h1})")
    fails += 0 if ok_hash else 1
    print(f"{len(tests) + 1 - fails}/{len(tests) + 1} passed")
    return 1 if fails else 0


if __name__ == "__main__":
    sys.exit(main())
