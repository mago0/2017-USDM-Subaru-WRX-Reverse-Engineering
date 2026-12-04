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

sys.dont_write_bytecode = True  # leave no __pycache__ in Findings/ (WS2's s0_ci.sh hygiene stage)
sys.path.insert(0, str(Path(__file__).resolve().parents[2]))  # .../tools

from write_pipeline import cvn as cvnmod  # noqa: E402
from write_pipeline import danger_tiers  # noqa: E402
from write_pipeline import undocumented as und  # noqa: E402
from write_pipeline import image as im  # noqa: E402
from write_pipeline.cli import main as cli_main  # noqa: E402
from write_pipeline.output import (BUILD_DIR, DEFAULT_S0_VERDICTS, DEFAULT_STOCK,  # noqa: E402
                                   DEFAULT_TABLE_MAP, LABEL_TOKEN, check_output_path)
from write_pipeline.pipeline import EDIT_SCHEMA, LABEL, run, static_guard  # noqa: E402
from write_pipeline.resolver import (MISMATCH, POLICY_REQUIRE_GHIDRA, POLICY_REQUIRE_VERIFIED,  # noqa: E402
                                     UNRESOLVED, VERIFIED, S0CsvResolver, Verdict)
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


# --- CVN / CRC model (static reading of 0x78C0C; reported, never edited) ----------------

def test_cvn_model_stock_values():
    s = stock()
    assert cvnmod.crc16(s) == cvnmod.crc16_bitwise(s) == 0x978E
    assert cvnmod.cvn(s) == 0xAD4918CF  # pin; to be compared with a live mode 09 read of stock (L0)


def test_cvn_half_small_vector():
    # rotl1(0x8001) = 0x0003; rotl1(0x0002 + 0x0003) = 0x000A; rotl1((0xFFFF + 0x000A) & 0xFFFF) = 0x0012
    assert cvnmod.cvn_half(bytes.fromhex("8001 0002 ffff"), 0, 6) == 0x0012


def test_cvn_reported_and_changes_with_edit():
    r0 = run(stock(), edits(), tmap(), cvn_report=True)
    assert not r0.report["cvn"]["cvn_changed"]
    r1 = run(stock(), edits({"table": TEST_TABLE, "value": 10.01}), tmap(), cvn_report=True)
    c = r1.report["cvn"]
    assert c["cvn_changed"]
    # 0x31DD4 is in the first CVN half (0x10000-0x64F2F) and in the CRC range; the correction word
    # 0x1FFFFE is outside both CVN halves and the CRC range, so only the high half and the CRC move.
    assert c["output"]["cvn_hi_0x10000_0x64F30"] != c["stock"]["cvn_hi_0x10000_0x64F30"]
    assert c["output"]["cvn_lo_0x64F30_0x1FFFE0"] == c["stock"]["cvn_lo_0x64F30_0x1FFFE0"]
    assert c["output"]["crc16"] != c["stock"]["crc16"]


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


class _FixedV:
    name = "fixed-verdict-test-resolver"

    def __init__(self, v):
        self.v = v

    def verdict(self, entry):
        return self.v


def test_resolver_hook():
    ed = edits({"table": TEST_TABLE, "value": 10.01})
    r = run(stock(), ed, tmap())
    assert r.report["edits"][0]["resolver"]["status"] == "NOT_CHECKED"
    expect_abort(lambda: run(stock(), ed, tmap(), resolver=_Fixed(MISMATCH)), "MISMATCH")
    run(stock(), ed, tmap(), resolver=_Fixed(UNRESOLVED))  # warn policy proceeds
    expect_abort(lambda: run(stock(), ed, tmap(), resolver=_Fixed(UNRESOLVED),
                             policy=POLICY_REQUIRE_VERIFIED), "needs VERIFIED")
    run(stock(), ed, tmap(), resolver=_Fixed(VERIFIED), policy=POLICY_REQUIRE_VERIFIED)


def _s0():
    return S0CsvResolver(DEFAULT_S0_VERDICTS, im.STOCK_SHA256)


def _first_plain(res, status):
    """First plain, protected-range-clean table with this S0 verdict (robust to WS2 progress)."""
    for e in tmap().entries:
        if e.editable_reason() is None and e.layout == "plain" and res.verdict(e).status == status:
            try:
                static_guard(e)
            except im.PipelineAbort:
                continue
            return e
    raise AssertionError(f"no plain table with verdict {status}")


_UNRES = None


def _s0_unres():
    """(resolver, verdict file path, table): a copy of the S0 outputs under build/ with one plain table
    forced UNRESOLVED, so UNRESOLVED paths stay tested however far WS2 gets."""
    global _UNRES
    if _UNRES is None:
        import csv as _csv
        d = BUILD_DIR / "wp-test-s0"  # outside wp-test/, which the CLI test recreates
        d.mkdir(parents=True, exist_ok=True)
        res, first = _s0(), _first_plain(_s0(), VERIFIED)
        tiers = danger_tiers.load()  # a Tier 1/2 table would get the Ghidra policy under any --policy
        target = next(e for e in tmap().entries
                      if e is not first and e.editable_reason() is None and e.layout == "plain"
                      and not _protected(e) and res.verdict(e).status == VERIFIED and e.type in ("2D", "3D")
                      and e.row.get("axis_x_address") and (e.address, e.name) not in tiers)
        with open(DEFAULT_S0_VERDICTS, newline="") as f:
            rows = list(_csv.DictReader(f))
        for r in rows:
            if int(r["storageaddress"], 16) == target.address and r["name"] == target.name:
                r["verdict"], r["decoders"], r["reasons"] = UNRESOLVED, "", "TEST_FORCED"
        path = d / "s0_verdicts.csv"
        with open(path, "w", newline="") as f:
            w = _csv.DictWriter(f, fieldnames=list(rows[0].keys()), lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
        shutil.copy(DEFAULT_S0_VERDICTS.with_name("s0_descriptors.csv"), d / "s0_descriptors.csv")
        _UNRES = (S0CsvResolver(path, im.STOCK_SHA256), path, target)
    return _UNRES


def test_s0_resolver_plugin():
    res = _s0()
    assert sum(res.counts.values()) == len(tmap().entries)
    assert set(res.counts) <= {VERIFIED, MISMATCH, UNRESOLVED}
    ver = _first_plain(res, VERIFIED)
    res, _, unr = _s0_unres()
    assert res.verdict(unr).status == UNRESOLVED
    raw_v, raw_u = ver.read_raw(stock())[0], unr.read_raw(stock())[0]
    ed_v = edits({"table": ver.name, "units": "raw", "cells": {"0": raw_v}})
    ed_u = edits({"table": unr.name, "units": "raw", "cells": {"0": raw_u}})
    # warn: both proceed, verdicts recorded
    r = run(stock(), ed_u, tmap(), resolver=res)
    assert r.report["edits"][0]["resolver"]["status"] == UNRESOLVED
    assert r.report["resolver"]["verdicts"] == {unr.name: UNRESOLVED}
    # require-verified: UNRESOLVED aborts, VERIFIED proceeds
    expect_abort(lambda: run(stock(), ed_u, tmap(), resolver=res, policy=POLICY_REQUIRE_VERIFIED),
                 "needs VERIFIED")
    r = run(stock(), ed_v, tmap(), resolver=res, policy=POLICY_REQUIRE_VERIFIED)
    assert r.report["edits"][0]["resolver"]["status"] == VERIFIED and r.output == stock()


def test_s0_ghidra_policy():
    """require-verified-ghidra: VERIFIED and 'ghidra' in the S0 decoders column."""
    res = _s0()
    with_g = without_g = None
    for e in tmap().entries:
        if e.editable_reason() or e.layout != "plain":
            continue
        try:
            static_guard(e)
        except im.PipelineAbort:
            continue
        v = res.verdict(e)
        if v.status != VERIFIED:
            continue
        if v.ghidra_checked:
            with_g = with_g or e
        else:
            without_g = without_g or e
    assert with_g is not None
    ed = lambda e: edits({"table": e.name, "units": "raw", "cells": {"0": e.read_raw(stock())[0]}})  # noqa: E731
    r = run(stock(), ed(with_g), tmap(), resolver=res, policy=POLICY_REQUIRE_GHIDRA)
    assert r.report["edits"][0]["resolver"]["evidence"] in ("static+ghidra", "")
    assert "ghidra" in r.report["edits"][0]["resolver"]["decoders"]
    if without_g is not None:  # e.g. emulator-only evidence; may disappear as WS2 progresses
        run(stock(), ed(without_g), tmap(), resolver=res, policy=POLICY_REQUIRE_VERIFIED)
        expect_abort(lambda: run(stock(), ed(without_g), tmap(), resolver=res, policy=POLICY_REQUIRE_GHIDRA),
                     "Ghidra cross-check")
    fake = _Fixed(VERIFIED)  # VERIFIED with no decoders recorded
    expect_abort(lambda: run(stock(), ed(with_g), tmap(), resolver=fake, policy=POLICY_REQUIRE_GHIDRA),
                 "Ghidra cross-check")


def test_emulator_only_evidence():
    """Emulator-only VERIFIED rows: require-verified accepts them with a report note;
    require-verified-ghidra refuses them."""
    res = _s0()
    emu = next((e for e in tmap().entries
                if e.editable_reason() is None and e.layout == "plain" and not _protected(e)
                and res.verdict(e).emulator_only), None)
    v = Verdict(VERIFIED, "", "t", "own+capstone-hand+emulator")
    assert v.emulator_only and not v.ghidra_checked and "emulator-only" in v.evidence_note()
    assert Verdict(VERIFIED, "", "t", "own+ghidra+emulator").evidence_note() == ""
    assert "without a Ghidra" in Verdict(VERIFIED, "", "t", "own+capstone-auto").evidence_note()
    # WS2's evidence column (s0-m8+) takes precedence over the decoders column
    marked = Verdict(VERIFIED, "", "t", "own+capstone-hand+ghidra", "emulator-only")
    assert marked.emulator_only and not marked.ghidra_checked
    assert Verdict(VERIFIED, "", "t", "own+ghidra", "static+ghidra").ghidra_checked
    assert not Verdict(VERIFIED, "", "t", "own+ghidra", "something-new").ghidra_checked  # unknown class: not enough
    expect_abort(lambda: run(stock(), edits({"table": TEST_TABLE, "units": "raw", "value": 1000}), tmap(),
                             resolver=_FixedV(marked), policy=POLICY_REQUIRE_GHIDRA), "emulator-only evidence")
    res_ev = _s0()
    if any(r.get("evidence") for r in res_ev.rows.values()):
        counts = {}
        for r in res_ev.rows.values():
            if r["verdict"] == VERIFIED:
                counts[r.get("evidence", "")] = counts.get(r.get("evidence", ""), 0) + 1
        assert set(counts) <= {"static+ghidra", "emulator-only"}, counts
    if emu is None:
        print("    no emulator-only VERIFIED table in s0_verdicts.csv; live-data part skipped")
        return
    ed = edits({"table": emu.name, "units": "raw", "cells": {"0": emu.read_raw(stock())[0]}})
    r = run(stock(), ed, tmap(), resolver=res, policy=POLICY_REQUIRE_VERIFIED)
    assert "emulator-only" in r.report["edits"][0]["evidence_note"]
    expect_abort(lambda: run(stock(), ed, tmap(), resolver=res, policy=POLICY_REQUIRE_GHIDRA),
                 "emulator-only evidence")
    g = next(e for e in tmap().entries if e.editable_reason() is None and e.layout == "plain"
             and not _protected(e) and res.verdict(e).ghidra_checked)
    r = run(stock(), edits({"table": g.name, "units": "raw", "cells": {"0": g.read_raw(stock())[0]}}), tmap(),
            resolver=res, policy=POLICY_REQUIRE_VERIFIED)
    assert r.report["edits"][0]["evidence_note"] == ""


def test_s0_resolver_guards():
    d = BUILD_DIR / "wp-test"
    d.mkdir(parents=True, exist_ok=True)
    rows = DEFAULT_S0_VERDICTS.read_text().splitlines()
    bad = d / "s0_wrong_sha.csv"
    bad.write_text("\n".join([rows[0]] + [r.replace(im.STOCK_SHA256, "0" * 64) for r in rows[1:3]]) + "\n")
    expect_abort(lambda: S0CsvResolver(bad, im.STOCK_SHA256), "not produced against the stock image")
    expect_abort(lambda: S0CsvResolver(d / "missing.csv", im.STOCK_SHA256), "not found")
    few = d / "s0_two_rows.csv"
    few.write_text("\n".join(rows[:3]) + "\n")
    r = S0CsvResolver(few, im.STOCK_SHA256)
    assert r.verdict(tmap().by_name[TEST_TABLE]).detail == "no row in the S0 verdict file"


# --- axis edits (guarded: raw only, S0 VERIFIED parent, S0-typed axis, monotonic) ------------

def _axis_case():
    """First S0-VERIFIED plain 3D table whose x axis S0 types and that has a gap > 1 between points."""
    from write_pipeline.pipeline import _axis_entry
    res = _s0()
    for e in tmap().entries:
        if e.type != "3D" or e.editable_reason() or e.layout != "plain":
            continue
        if res.verdict(e).status != VERIFIED or not e.row.get("axis_x_address"):
            continue
        spec = {"units": "raw"}
        try:
            ax = _axis_entry(e, "x", spec, tmap(), res)
        except im.PipelineAbort:
            continue
        vals = ax.read_raw(stock())
        if all(b > a for a, b in zip(vals, vals[1:])):
            for i in range(1, len(vals)):
                if vals[i] - vals[i - 1] > 1:
                    return e, ax, vals, i
    raise AssertionError("no axis test case")


def test_axis_edit_guarded():
    res = _s0()
    e, ax, vals, i = _axis_case()
    same = run(stock(), edits({"table": e.name, "axis": "x", "units": "raw", "values": vals}), tmap(),
               resolver=res, policy=POLICY_REQUIRE_VERIFIED)
    assert same.output == stock()
    new = list(vals)
    new[i] -= 1  # still strictly increasing (gap > 1)
    r = run(stock(), edits({"table": e.name, "axis": "x", "units": "raw", "cells": {str(i): new[i]}}),
            tmap(), resolver=res, policy=POLICY_REQUIRE_VERIFIED)
    assert ax.read_raw(r.output) == new and im.fa20sum16(r.output) == 0x5AA5
    rng = (ax.cell_addr(i), ax.cell_addr(i) + ax.width)
    diff = {a for a in range(im.IMAGE_SIZE) if r.output[a] != stock()[a]}
    assert diff <= set(range(*rng)) | {im.CORRECTION_ADDR, im.CORRECTION_ADDR + 1}
    owners = r.report["changed_ranges"][0]["owners"]
    assert f"{e.name} [axis x]" in owners  # shared-axis users are all listed
    bad = list(vals)
    bad[i] = vals[i - 1]  # breaks strict monotonicity
    expect_abort(lambda: run(stock(), edits({"table": e.name, "axis": "x", "units": "raw", "values": bad}),
                             tmap(), resolver=res), "strictly increasing")
    expect_abort(lambda: run(stock(), edits({"table": e.name, "axis": "x", "values": vals}), tmap(),
                             resolver=res), "units 'raw'")
    expect_abort(lambda: run(stock(), edits({"table": e.name, "axis": "x", "units": "raw", "values": vals}),
                             tmap()), "need the S0 resolver")
    ures, _, unr = _s0_unres()
    expect_abort(lambda: run(stock(), edits({"table": unr.name, "axis": "x", "units": "raw", "values": [0]}),
                             tmap(), resolver=ures), "VERIFIED")


# --- Tier 1/2 tables (data/danger_tiers.csv, derived from FLASH_DANGER_RANKING.md) ------------

def test_danger_tiers_in_sync_with_ranking_doc():
    """Fails when FLASH_DANGER_RANKING.md (or its inputs) changed and danger_tiers.csv was not regenerated:
    python3 -m write_pipeline.danger_tiers --write"""
    assert danger_tiers.OUT.read_text() == danger_tiers.render(danger_tiers.derive())


def test_danger_tiers_content():
    t = danger_tiers.load()
    names = {n: tier for (_, n), tier in t.items()}
    for n in ("Base Timing (EGR Off, TGV Open)", "Base Timing (EGR Active, TGV Closed)",
              "Cranking Fuel RPM Multiplier (TGV Closed)", "Warm-Up Enrichment (TGV Open)",
              "DAM Step Gain (FLKC Cell)"):
        assert names.get(n) == 1, n
    for n in ("Pedal Limits Disable", "EGR Enable", "Fail-Safe Rev Limit (Rail Pressure Fault)",
              "Full-Load Reference Brake Torque (Monitor)", DTC_P000A):
        assert names.get(n) == 2, n
    dtc = [e for e in tmap().entries if e.layout == "dtcpair"]
    assert all(names.get(e.name) == 2 for e in dtc) and len(dtc) == 228
    assert TEST_TABLE not in names


def test_danger_tiers_drift_detected():
    text = danger_tiers.RANKING.read_text()
    base = danger_tiers.derive(text)
    # dropping the DAM row removes a Tier 1 table; a new Tier 1 item adds one
    no_dam = "\n".join(l for l in text.splitlines() if "**DAM**" not in l)
    assert danger_tiers.derive(no_dam) != base
    extra = text.replace("**FUEL_ROLE** (D-34:", "**FUEL_ROLE** (D-34, D-01:")
    assert len(danger_tiers.derive(extra)) == len(base) + 1
    bad = text.replace("**PEDALLIM** (U-01:", "**PEDALLIM** (none:").replace("`0x0625C3`", "x")
    try:
        danger_tiers.derive(bad)
    except ValueError as e:
        assert "no table derived" in str(e)
    else:
        raise AssertionError("a ranking row with no table must fail")


def test_tier_policy_raises_policy():
    res = _s0()
    without_g = next((e for e in tmap().entries
                      if e.editable_reason() is None and e.layout == "plain"
                      and res.verdict(e).status == VERIFIED and not res.verdict(e).ghidra_checked
                      and not _protected(e)), None)
    target = without_g or tmap().by_name[TEST_TABLE]
    ed = edits({"table": target.name, "units": "raw", "cells": {"0": target.read_raw(stock())[0]}})
    tp = lambda e: ((POLICY_REQUIRE_GHIDRA, "Tier 9 test") if e.name == target.name else (None, ""))  # noqa: E731
    if without_g is not None:
        run(stock(), ed, tmap(), resolver=res, policy="warn")  # passes without the tier policy
        expect_abort(lambda: run(stock(), ed, tmap(), resolver=res, policy="warn", table_policy=tp),
                     "Ghidra cross-check", "Tier 9 test")
    fake = _Fixed(VERIFIED)  # no decoders recorded -> tier policy must refuse
    expect_abort(lambda: run(stock(), ed, tmap(), resolver=fake, policy="warn", table_policy=tp), "Ghidra")
    r = run(stock(), ed, tmap(), resolver=fake, policy="warn")
    assert r.report["edits"][0]["policy_applied"] == "warn"


# --- keep-stock cells (FLASH_DANGER_RANKING.md 2.1): refused unless overridden per byte -------------

def test_keep_stock_in_sync_and_covering():
    assert danger_tiers.KEEP_OUT.read_text() == danger_tiers.render(danger_tiers.derive_keep_stock(),
                                                                    danger_tiers.KEEP_HEADER)
    text = danger_tiers.RANKING.read_text()
    # a masked 2.1 row (bit-level spans come from failsafe_protected_cells.csv) naming an address that
    # file does not cover must fail
    bad = text.replace("EGR Enable `0x37C0A` bit5,", "EGR Enable `0x37C0A` bit5, `0x0500AA`,")
    assert bad != text
    try:
        danger_tiers.derive_keep_stock(bad)
    except ValueError as e:
        assert "0x500AA" in str(e)
    else:
        raise AssertionError("an uncovered 2.1 address must fail")
    ks = danger_tiers.load_keep_stock()
    assert any(s_ <= 0x37C0A <= e_ and m & 0x20 for s_, e_, m, _ in ks)
    assert any(s_ <= 0x63344 <= e_ for s_, e_, m, _ in ks)  # every Fail-Safe cell
    assert not any(s_ <= 0x4CAC4 <= e_ for s_, e_, m, _ in ks)  # P000A Enabled cell is not keep-stock


def _ks_run(*items, allow=(), resolver=None):
    return run(stock(), edits(*items), tmap(), resolver=resolver or _s0(), policy=POLICY_REQUIRE_VERIFIED,
               keep_stock=danger_tiers.load_keep_stock(), allow_keep_stock=allow)


def test_keep_stock_refused_and_overridden():
    egr = {"table": EGR_ENABLE, "units": "raw", "value": 0}
    expect_abort(lambda: _ks_run(egr), "0x037C0A is a keep-stock cell", "--allow-keep-stock 0x037C0A")
    r = _ks_run(egr, allow=[0x37C0A])
    assert r.output[0x37C0A] == 0x00
    used = r.report["keep_stock"]["overrides_used"]
    assert [u["address"] for u in used] == ["0x037C0A"] and used[0]["table"] == EGR_ENABLE
    assert r.report["edits"][0]["policy_applied"] == POLICY_REQUIRE_GHIDRA
    assert r.report["edits"][0]["keep_stock_overrides"] == used
    # writing the stock value back needs no override
    _ks_run({"table": EGR_ENABLE, "units": "raw", "value": 1})
    # an override must be used, and needs the Ghidra policy
    expect_abort(lambda: _ks_run(egr, allow=[0x37C0A, 0x4CA82]), "matched no changed keep-stock cell", "0x04CA82")
    expect_abort(lambda: _ks_run(egr, allow=[0x37C0A], resolver=_Fixed(VERIFIED)), "keep-stock override needs")
    expect_abort(lambda: _ks_run(egr, allow=["0x37C0A"]), "one byte address")
    # library default: not enforced
    run(stock(), edits(egr), tmap())


def test_keep_stock_dtc_cells_bit_level():
    # Enabled cell outside 2.1 (P000A) may change; its Fail-Safe cell is keep-stock
    e = tmap().by_name[DTC_P000A]
    en, fs = e.read_raw(stock())
    _ks_run({"table": DTC_P000A, "units": "raw", "cells": {"0": 1 - en}})
    expect_abort(lambda: _ks_run({"table": DTC_P000A, "units": "raw", "cells": {"1": 1 - fs}}),
                 f"0x{e.cell_addr(1):06X} is a keep-stock cell")
    # P0400 Enabled (0x4CA82 mask 0x10) is keep-stock; another DTC bit in the same byte is not
    p0400 = next(t for t in tmap().entries if t.layout == "dtcpair" and t.address == 0x4CA82
                 and t.field_mask == 0x10)
    other = next(t for t in tmap().entries if t.layout == "dtcpair" and t.address == 0x4CA82
                 and t.field_mask != 0x10)
    expect_abort(lambda: _ks_run({"table": p0400.name, "units": "raw",
                                  "cells": {"0": 1 - p0400.read_raw(stock())[0]}}), "0x04CA82 is a keep-stock")
    _ks_run({"table": other.name, "units": "raw", "cells": {"0": 1 - other.read_raw(stock())[0]}})
    r = _ks_run({"table": p0400.name, "units": "raw", "cells": {"0": 1 - p0400.read_raw(stock())[0]}},
                allow=[0x4CA82])
    assert r.report["keep_stock"]["overrides_used"][0]["address"] == "0x04CA82"


def _protected(e) -> bool:
    try:
        static_guard(e)
        return False
    except im.PipelineAbort:
        return True


def test_s0_freshness_parser():
    """The s0_ci.sh output parser used by tests/test_s0_freshness.py (the run itself is a separate stage)."""
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import test_s0_freshness as fr
    v, d = fr.CONSUMED
    assert fr.check(f"PASS {v} is current\nPASS {d} is current\n") == []
    stale = fr.check(f"FAIL {v} is stale (re-run with --update, review, commit)\nPASS {d} is current\n")
    assert len(stale) == 1 and "stale" in stale[0]
    assert len(fr.check("S0 CI: 1 failure(s)\n")) == 2


def test_shared_axis_copy_refused():
    """S0 note ALSO_READ_WITH_AXIS: a second axis copy is read with the table; axis edits are refused (the
    copy would not change), data edits proceed with a report note. Uses the live note when WS2 has one,
    else a copy of the S0 outputs under build/ with the note injected."""
    import csv as _csv
    res = _s0()
    hit = next((e for e in tmap().entries if e.layout == "plain" and e.editable_reason() is None
                and res.shared_axis_notes(e)), None)
    if hit is None:
        d = BUILD_DIR / "wp-test-s0-axis"
        d.mkdir(parents=True, exist_ok=True)
        _, ax, _, _ = _axis_case()
        hit = tmap().by_name[ax.name.rsplit(" [axis", 1)[0]]
        with open(DEFAULT_S0_VERDICTS, newline="") as f:
            rows = list(_csv.DictReader(f))
        for r in rows:
            if int(r["storageaddress"], 16) == hit.address and r["name"] == hit.name:
                r["notes"] = ";".join(x for x in (r["notes"], "ALSO_READ_WITH_AXIS:0x0 (test)") if x)
        with open(d / "s0_verdicts.csv", "w", newline="") as f:
            w = _csv.DictWriter(f, fieldnames=list(rows[0].keys()), lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
        shutil.copy(DEFAULT_S0_VERDICTS.with_name("s0_descriptors.csv"), d / "s0_descriptors.csv")
        res = S0CsvResolver(d / "s0_verdicts.csv", im.STOCK_SHA256)
    note = res.shared_axis_notes(hit)
    assert note and note[0].startswith("ALSO_READ_WITH_AXIS")
    vals = None
    axis = "x" if hit.row.get("axis_x_address") else "y"  # 2D tables carry their axis as y in the defs
    try:
        addr, n = tmap().axis_ref(hit, axis)
        st = res.axis_type(addr, n)
        if st:
            fake = TableEntry("ax", "", "2D", st, addr, 0, n, "x", "", "", "", "big", {})
            vals = fake.read_raw(stock())
    except im.PipelineAbort:
        pass
    assert vals, "stock axis values should be readable"
    expect_abort(lambda: run(stock(), edits({"table": hit.name, "axis": axis, "units": "raw",
                                             "values": vals or [0]}), tmap(), resolver=res),
                 "axis edit refused", "ALSO_READ_WITH_AXIS", "leave that copy unchanged")
    r = run(stock(), edits({"table": hit.name, "units": "raw", "cells": {"0": hit.read_raw(stock())[0]}}),
            tmap(), resolver=res)
    assert "axis edits refused" in r.report["edits"][0]["shared_axis_note"]
    assert r.output == stock()


# --- undocumented calibration (data/undocumented_calibration.csv): refused, no override ---------------

def test_undocumented_list_loads():
    items = und.load()
    starts = {it.start for it in items}
    for a in (0x3CFBB, 0x3D00B, 0x3CFFB, 0x22BE2):
        assert a in starts, hex(a)
    film = next(it for it in items if it.start == 0x3CFBB)
    assert film.end == 0x3CFFA and film.readers == (0x1052B4,)
    axis = next(it for it in items if it.start == 0x3CFAB)
    assert axis.readers == (0x1052B4,)  # "see 0x3CFBB" inherits the reader
    # no defined, editable table overlaps an undocumented entry today
    assert not [e.name for e in tmap().entries if e.editable_reason() is None and und.overlapping(items, e.regions())]


def test_undocumented_overlap_refused():
    e = tmap().by_name[TEST_TABLE]
    fake = und.Item(e.address + 1, e.address + 1, "scalar", "test role", "test evidence", "abc1234", ())
    msg = expect_abort(lambda: run(stock(), edits({"table": TEST_TABLE, "value": 10.01}), tmap(),
                                   undocumented=[fake]),
                       "no definition names", "0x31DD5", "test role", "test evidence", "no override")
    assert "abc1234" in msg
    # under every policy and resolver, and with keep-stock overrides offered
    for pol in ("warn", POLICY_REQUIRE_VERIFIED):
        expect_abort(lambda: run(stock(), edits({"table": TEST_TABLE, "value": 10.01}), tmap(), resolver=_s0(),
                                 policy=pol, undocumented=[fake]), "no definition names")
    # adjacent (non-overlapping) entry is fine
    near = und.Item(e.address + 2, e.address + 3, "scalar", "r", "ev", "c", ())
    run(stock(), edits({"table": TEST_TABLE, "value": 10.01}), tmap(), undocumented=[near])
    # an axis edit that overlaps is refused too
    _, ax, vals, _ = _axis_case()
    parent = ax.name.rsplit(" [axis", 1)[0]
    on_axis = und.Item(ax.address, ax.address, "axis", "r", "ev", "c", ())
    expect_abort(lambda: run(stock(), edits({"table": parent, "axis": "x", "units": "raw", "values": vals}),
                             tmap(), resolver=_s0(), undocumented=[on_axis]), "no definition names")


def test_undocumented_reader_note():
    res = _s0()
    target = next((e for e in tmap().entries if e.editable_reason() is None and e.layout == "plain"
                   and not _protected(e)
                   and und.shared_reader_note(res.rows.get((e.address, e.name)), und.load(), und.FunctionIndex())),
                  None)
    assert target is not None, "expected at least one defined table sharing a reader with undocumented data"
    r = run(stock(), edits({"table": target.name, "units": "raw", "cells": {"0": target.read_raw(stock())[0]}}),
            tmap(), resolver=res)
    note = r.report["edits"][0]["undocumented_reader_note"]
    assert note.startswith("reader shares undocumented calibration") and "FUN_" in note
    r = run(stock(), edits({"table": TEST_TABLE, "value": 10.01}), tmap(), resolver=res)
    assert r.report["edits"][0]["undocumented_reader_note"] == ""
    assert und.shared_reader_note(None, und.load(), und.FunctionIndex()) == ""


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
    assert rep["resolver"]["name"].startswith("S0 descriptor resolver")  # CLI default resolver
    assert "cvn" in rep and rep["cvn"]["cvn_changed"]
    assert cli_main(["verify", str(img)]) == 0
    ver = _first_plain(_s0(), VERIFIED)
    ok = outdir / "verified.json"
    ok.write_text(json.dumps(edits({"table": ver.name, "units": "raw",
                                    "cells": {"0": ver.read_raw(stock())[0]}})))
    assert cli_main(["apply", str(ok), "-o", str(outdir / "rv.bin"), "--policy", "require-verified"]) == 0
    _, upath, ut = _s0_unres()
    unr = outdir / "unresolved.json"
    unr.write_text(json.dumps(edits({"table": ut.name, "units": "raw", "cells": {"0": ut.read_raw(stock())[0]}})))
    sv = ["--s0-verdicts", str(upath)]
    assert cli_main(["apply", str(unr), "-o", str(outdir / "ru.bin"), "--policy", "require-verified"] + sv) == 2
    assert cli_main(["apply", str(unr), "-o", str(outdir / "rd.bin")] + sv) == 2  # default policy: require-verified
    assert cli_main(["apply", str(unr), "-o", str(outdir / "rw.bin"), "--policy", "warn"] + sv) == 0
    assert cli_main(["apply", str(unr), "-o", str(outdir / "rn.bin"), "--resolver", "none"]) == 2  # NOT_CHECKED
    assert cli_main(["apply", str(unr), "-o", str(outdir / "rn.bin"), "--resolver", "none",
                     "--policy", "warn"]) == 0
    assert rep["resolver"]["policy"] == "require-verified"
    # Tier 1/2: Base Timing gets require-verified-ghidra even under --policy warn
    bt = tmap().by_name["Base Timing (EGR Off, TGV Open)"]
    btj = outdir / "bt.json"
    btj.write_text(json.dumps(edits({"table": bt.name, "units": "raw", "cells": {"0": bt.read_raw(stock())[0]}})))
    assert cli_main(["apply", str(btj), "-o", str(outdir / "bt.bin"), "--policy", "warn"]) == 0
    btrep = json.loads((outdir / f"bt.{LABEL_TOKEN}.bin.report.json").read_text())
    assert btrep["edits"][0]["policy_applied"] == "require-verified-ghidra"
    assert "Tier 1" in btrep["edits"][0]["danger_tier"]
    # a tiers file naming a table without Ghidra evidence makes the CLI refuse it, even with warn
    fake_tiers = outdir / "tiers.csv"
    fake_tiers.write_text("storageaddress,name,tier,refs\n0x%06X,%s,2,test\n" % (bt.address, '"' + bt.name + '"'))
    assert cli_main(["apply", str(btj), "-o", str(outdir / "bt2.bin"), "--policy", "warn",
                     "--resolver", "none", "--danger-tiers", str(fake_tiers)]) == 2
    # keep-stock cells: refused by default (even with warn), allowed per byte, override recorded
    egr = outdir / "egr.json"
    egr.write_text(json.dumps(edits({"table": EGR_ENABLE, "units": "raw", "value": 0})))
    assert cli_main(["apply", str(egr), "-o", str(outdir / "egr.bin"), "--policy", "warn"]) == 2
    assert cli_main(["apply", str(egr), "-o", str(outdir / "egr.bin"), "--allow-keep-stock", "0x37C0A"]) == 0
    erep = json.loads((outdir / f"egr.{LABEL_TOKEN}.bin.report.json").read_text())
    assert erep["keep_stock"]["enforced"] and erep["keep_stock"]["overrides_used"][0]["address"] == "0x037C0A"
    for blanket in ("all", "0x37C0A-0x37C0B", "0x37C0A,0x4CA82", "*"):
        try:
            cli_main(["apply", str(egr), "-o", str(outdir / "egr2.bin"), "--allow-keep-stock", blanket])
        except SystemExit as e:
            assert e.code == 2
        else:
            raise AssertionError(f"blanket override {blanket!r} must be refused")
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
