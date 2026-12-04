"""Command line: apply | verify | show. Run from Findings/LF79103P/tools/:

    python3 -m write_pipeline apply EDITS.json -o ../../../build/out.bin
    python3 -m write_pipeline verify ../../../build/out.NOT_VALIDATED_FOR_FLASHING.bin
    python3 -m write_pipeline show "Table Name"
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

from . import image as im
from .output import (DEFAULT_S0_VERDICTS, DEFAULT_STOCK, DEFAULT_TABLE_MAP, check_output_path, display,
                     write_outputs)
from .pipeline import LABEL, run
from . import danger_tiers
from .resolver import POLICIES, POLICY_REQUIRE_GHIDRA, POLICY_REQUIRE_VERIFIED, NullResolver, S0CsvResolver
from .tablemap import TableMap


def cmd_apply(a) -> int:
    stock = im.load_stock(a.stock)
    out = check_output_path(Path(a.output), Path(a.stock), force=a.force)
    edits = json.loads(Path(a.edits).read_text())
    if a.resolver == "s0":
        resolver = S0CsvResolver(a.s0_verdicts, im.STOCK_SHA256)
    else:
        resolver = NullResolver()
    tiers = danger_tiers.load(Path(a.danger_tiers))

    def tier_policy(entry):
        t = tiers.get((entry.address, entry.name))
        if t is None:
            return None, ""
        return POLICY_REQUIRE_GHIDRA, f"Tier {t} (FLASH_DANGER_RANKING.md): {POLICY_REQUIRE_GHIDRA} applied"

    keep = danger_tiers.load_keep_stock(Path(a.keep_stock_cells))
    res = run(stock, edits, TableMap(a.table_map), resolver=resolver, policy=a.policy, cvn_report=True,
              table_policy=tier_policy, keep_stock=keep, allow_keep_stock=a.allow_keep_stock)
    paths = write_outputs(res, out, Path(a.stock))
    r = res.report
    print(f"{LABEL}")
    print(f"changed bytes {r['changed_bytes']}; correction {r['checksum']['stock_word']} -> "
          f"{r['checksum']['new_word']}; sum {r['checksum']['output_sum']}; "
          f"identical_to_stock={r['identical_to_stock']}")
    for e in r["edits"]:
        if e.get("evidence_note"):
            print(f"NOTE {e['table']}: {e['evidence_note']}")
        if e.get("shared_axis_note"):
            print(f"NOTE {e['table']}: {e['shared_axis_note']}")
        if e.get("undocumented_reader_note"):
            print(f"NOTE {e['table']}: {e['undocumented_reader_note']}")
    c = r["cvn"]
    print(f"CVN {c['stock']['cvn']} -> {c['output']['cvn']} (ECU-computed, not stored; changed={c['cvn_changed']})")
    for k, v in paths.items():
        print(f"{k}: {v}")
    return 0


def cmd_verify(a) -> int:
    """Check an image's size, markers and FA20Sum16, and diff it against stock."""
    data = Path(a.image).read_bytes()
    markers = im.check_markers(data)
    ok = all(v["ok"] for v in markers.values())
    s = im.fa20sum16(data) if len(data) == im.IMAGE_SIZE else None
    print(f"{display(Path(a.image))}: sha256 {im.sha256(data)}")
    for k, v in markers.items():
        print(f"  {'ok  ' if v['ok'] else 'FAIL'} {k} {v.get('value')}")
    print(f"  {'ok  ' if s == im.SUM_TARGET else 'FAIL'} FA20Sum16 "
          f"{'n/a' if s is None else f'0x{s:04X}'} (want 0x{im.SUM_TARGET:04X})")
    if s is not None:
        stock = im.load_stock(a.stock)
        from .pipeline import diff_addrs, group_ranges
        rngs = group_ranges(diff_addrs(stock, data))
        print(f"  differs from stock in {len(rngs)} range(s): " +
              ", ".join(f"0x{x:06X}-0x{y:06X}" for x, y in rngs[:20]))
    return 0 if ok and s == im.SUM_TARGET else 1


def cmd_show(a) -> int:
    tmap = TableMap(a.table_map)
    e = tmap.lookup(a.table, int(a.address, 0) if a.address else None)
    stock = im.load_stock(a.stock)
    print(f"{e.name} [{e.category}] {e.type} {e.storagetype} @0x{e.address:06X} cells={e.cells} "
          f"scale `{e.expression or 'x'}` {e.units}")
    why = e.editable_reason()
    print(f"editable: {'yes' if not why else 'no - ' + why}")
    if not why:
        print("regions: " + ", ".join(f"0x{a:06X}-0x{b:06X} mask 0x{m:02X}" for a, b, m in e.regions()))
    if not why:
        raw = e.read_raw(stock)
        print("raw: " + " ".join(str(v) for v in raw))
        from .pipeline import _eng_or_none
        print("eng: " + " ".join("undefined" if (x := _eng_or_none(e, v)) is None else f"{x:.6g}"
                                 for v in raw))
    return 0


def _one_address(v: str) -> int:
    """One hex byte address; ranges, lists and wildcards are refused (no blanket override)."""
    if not re.fullmatch(r"0[xX][0-9A-Fa-f]{1,6}", v.strip()):
        raise argparse.ArgumentTypeError(f"{v!r}: give one hex byte address like 0x04CA82")
    return int(v, 16)


def main(argv=None) -> int:
    p = argparse.ArgumentParser(prog="write_pipeline", description=f"LF79103P edit pipeline ({LABEL})")
    p.add_argument("--stock", default=str(DEFAULT_STOCK))
    p.add_argument("--table-map", default=str(DEFAULT_TABLE_MAP))
    sp = p.add_subparsers(dest="cmd", required=True)
    ap = sp.add_parser("apply", help="apply an edit list to a copy of stock")
    ap.add_argument("edits")
    ap.add_argument("-o", "--output", required=True)
    ap.add_argument("--force", action="store_true", help="overwrite an existing output")
    ap.add_argument("--policy", choices=POLICIES, default=POLICY_REQUIRE_VERIFIED,
                    help="require-verified (default): abort unless S0 VERIFIED; require-verified-ghidra: also "
                         "Ghidra cross-checked (advised for Tier 1/2 tables); warn: record verdicts, abort only "
                         "on MISMATCH")
    ap.add_argument("--resolver", choices=("s0", "none"), default="s0",
                    help="s0: WS2 verdicts from --s0-verdicts (default); none: NOT_CHECKED for every table")
    ap.add_argument("--s0-verdicts", default=str(DEFAULT_S0_VERDICTS))
    ap.add_argument("--keep-stock-cells", default=str(danger_tiers.KEEP_OUT),
                    help="FLASH_DANGER_RANKING.md 2.1 cells; edits that change them are refused")
    ap.add_argument("--allow-keep-stock", type=_one_address, action="append", default=[], metavar="0xADDR",
                    help="allow a change to ONE keep-stock byte address (repeat per byte); the table must "
                         "still pass require-verified-ghidra; every override is recorded in the report")
    ap.add_argument("--danger-tiers", default=str(danger_tiers.OUT),
                    help="Tier 1/2 tables (derived from FLASH_DANGER_RANKING.md); these always get "
                         "require-verified-ghidra, whatever --policy says")
    vp = sp.add_parser("verify", help="check markers + checksum of an image")
    vp.add_argument("image")
    shp = sp.add_parser("show", help="show a table's stock values")
    shp.add_argument("table", nargs="?")
    shp.add_argument("--address")
    a = p.parse_args(argv)
    try:
        return {"apply": cmd_apply, "verify": cmd_verify, "show": cmd_show}[a.cmd](a)
    except im.PipelineAbort as e:
        print(f"ABORT: {e}", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
