"""Edit list -> edited in-memory copy -> whitelist -> checksum -> markers -> report.

The stock bytes passed in are never mutated; all edits go to a bytearray copy. Every failure
raises PipelineAbort before anything is written.
"""
from __future__ import annotations

from dataclasses import dataclass, field

from . import cvn as cvnmod
from . import image as im
from . import undocumented as und
from .resolver import NullResolver, POLICIES, POLICY_REQUIRE_GHIDRA, POLICY_WARN, gate, strictest
from .tablemap import TableMap, TableEntry

LABEL = "NOT VALIDATED FOR FLASHING"
TOOL_VERSION = "write_pipeline v1.9"
EDIT_SCHEMA = "lf79-write-pipeline-edits/1"
REPORT_SCHEMA = "lf79-write-pipeline-report/1"


@dataclass
class Result:
    output: bytes
    report: dict
    whitelist: dict = field(default_factory=dict)  # byte address -> declared bit mask


def _overlaps(a: tuple[int, int], b: tuple[int, int]) -> bool:
    return a[0] < b[1] and b[0] < a[1]


def static_guard(entry: TableEntry) -> None:
    """Refuse a declared region outside the image or over a protected region."""
    for s, e, _ in entry.regions():
        if s < 0 or e > im.IMAGE_SIZE or s >= e:
            raise im.PipelineAbort(f"{entry.name}: range 0x{s:X}-0x{e:X} outside the image")
        for ps, pe, why in im.PROTECTED_RANGES:
            if _overlaps((s, e), (ps, pe)):
                raise im.PipelineAbort(f"{entry.name}: range 0x{s:X}-0x{e:X} overlaps protected "
                                       f"0x{ps:X}-0x{pe:X} ({why})")


def diff_addrs(a: bytes, b: bytes) -> list[int]:
    if len(a) != len(b):
        raise im.PipelineAbort(f"size changed: {len(a)} -> {len(b)}")
    out, blk = [], 4096
    for off in range(0, len(a), blk):
        if a[off:off + blk] != b[off:off + blk]:
            out.extend(i for i in range(off, min(off + blk, len(a))) if a[i] != b[i])
    return out


def enforce_whitelist(stock: bytes, out: bytes, allowed: dict[int, int], stage: str) -> list[int]:
    """Every bit that differs from stock must be a declared bit (allowed: addr -> byte mask)
    or part of the correction word."""
    allow = dict(allowed)
    allow[im.CORRECTION_ADDR] = allow[im.CORRECTION_ADDR + 1] = 0xFF
    changed = diff_addrs(stock, out)
    bad = [a for a in changed if (stock[a] ^ out[a]) & ~allow.get(a, 0) & 0xFF]
    if bad:
        shown = ", ".join(f"0x{a:06X}" for a in bad[:8])
        raise im.PipelineAbort(f"[{stage}] {len(bad)} byte(s) with changed bits outside the whitelist: {shown}"
                               + (" ..." if len(bad) > 8 else ""))
    return changed


def group_ranges(addrs: list[int]) -> list[tuple[int, int]]:
    out: list[list[int]] = []
    for a in addrs:
        if out and a == out[-1][1]:
            out[-1][1] = a + 1
        else:
            out.append([a, a + 1])
    return [(s, e) for s, e in out]


def _eng_or_none(entry: TableEntry, raw: int):
    """Engineering value, or None where the scaling is undefined (e.g. a pole at raw 0)."""
    try:
        return entry.to_eng(raw)
    except im.PipelineAbort:
        return None


def _runs(allowed: dict[int, int]) -> list[tuple[int, int, int]]:
    """Compress addr -> mask into (start, end, mask) runs of equal mask."""
    out: list[list[int]] = []
    for a in sorted(allowed):
        m = allowed[a]
        if out and out[-1][1] == a and out[-1][2] == m:
            out[-1][1] = a + 1
        else:
            out.append([a, a + 1, m])
    return [tuple(r) for r in out]


def _axis_entry(table: TableEntry, axis: str, spec: dict, tmap: TableMap, resolver) -> TableEntry:
    """A plain TableEntry for one axis of a table. Guarded: raw units only; the parent table must be
    S0 VERIFIED (whatever the policy) and the S0 descriptors must agree on the axis type and length."""
    if axis not in ("x", "y"):
        raise im.PipelineAbort(f"{table.name}: axis must be 'x' or 'y'")
    if spec.get("units") != "raw":
        raise im.PipelineAbort(f"{table.name}: axis edits need units 'raw' (the table map has no axis scaling)")
    if table.layout != "plain":
        raise im.PipelineAbort(f"{table.name}: axis edits are only for plain tables")
    if not hasattr(resolver, "axis_type"):
        raise im.PipelineAbort(f"{table.name}: axis edits need the S0 resolver (axis storage type)")
    v = resolver.verdict(table)
    if v.status != "VERIFIED":
        raise im.PipelineAbort(f"{table.name}: axis edits need an S0 VERIFIED table, got {v.status}")
    shared = resolver.shared_axis_notes(table) if hasattr(resolver, "shared_axis_notes") else []
    if shared:
        raise im.PipelineAbort(
            f"{table.name}: axis edit refused - S0 reports the table is also read with another axis copy "
            f"({'; '.join(shared)}); an edit of the definition's axis would leave that copy unchanged, so the "
            "readers would disagree")
    addr, npts = tmap.axis_ref(table, axis)
    st = resolver.axis_type(addr, npts)
    if st is None:
        raise im.PipelineAbort(f"{table.name}: S0 descriptors do not give one type for the {axis} axis "
                               f"at 0x{addr:X} with {npts} points")
    row = {"_parent": table}
    return TableEntry(f"{table.name} [axis {axis}]", table.category, "2D", st, addr, 0, npts, "x",
                      "raw axis", "", "", "big", row)


def _shared_axis_note(resolver, table: TableEntry) -> str:
    notes = resolver.shared_axis_notes(table) if hasattr(resolver, "shared_axis_notes") else []
    if not notes:
        return ""
    return ("axis edits refused for this table: S0 reports a second axis copy read with it ("
            + "; ".join(notes) + "); data edits are not affected")


def _require_monotonic_axis(entry: TableEntry, old: list[int], new: list[int]) -> None:
    """The lookup routines bisect axes, so an edited axis must keep the stock direction, strictly."""
    inc = all(b > a for a, b in zip(old, old[1:]))
    dec = all(b < a for a, b in zip(old, old[1:]))
    if not (inc or dec):
        raise im.PipelineAbort(f"{entry.name}: stock axis is not strictly monotonic; refusing to edit it")
    ok = all((b > a) if inc else (b < a) for a, b in zip(new, new[1:]))
    if not ok:
        raise im.PipelineAbort(f"{entry.name}: edited axis is not strictly "
                               f"{'increasing' if inc else 'decreasing'} like stock")


def _parse_addr(v):
    if v is None:
        return None
    return int(v, 0) if isinstance(v, str) else int(v)


def _targets(entry: TableEntry, spec: dict) -> dict[int, float]:
    keys = [k for k in ("value", "values", "cells") if k in spec]
    if len(keys) != 1:
        raise im.PipelineAbort(f"{entry.name}: give exactly one of value / values / cells")
    k = keys[0]
    if k == "value":
        if entry.cells != 1:
            raise im.PipelineAbort(f"{entry.name}: 'value' needs a 1-cell table "
                                   f"(this one has {entry.cells}); use 'cells' or 'values'")
        return {0: spec["value"]}
    if k == "values":
        vals = spec["values"]
        if len(vals) != entry.cells:
            raise im.PipelineAbort(f"{entry.name}: 'values' has {len(vals)} items, table has {entry.cells}")
        return dict(enumerate(vals))
    return {int(i): v for i, v in spec["cells"].items()}


def run(stock: bytes, edits: dict, tmap: TableMap, resolver=None, policy: str = POLICY_WARN,
        _mutate=None, cvn_report: bool = False, table_policy=None, keep_stock=None,
        allow_keep_stock=(), undocumented=None) -> Result:
    """Apply an edit list to a copy of stock. `_mutate` is a test-only fault-injection hook.

    `table_policy(entry) -> (policy or None, note)` can raise the policy for single tables (the CLI uses it
    for Tier 1/2 tables of FLASH_DANGER_RANKING.md); the strictest of it and `policy` applies.

    `keep_stock` [(start, end inclusive, mask, label)] lists FLASH_DANGER_RANKING.md §2.1 cells: an edit that
    changes any of their bits aborts unless that byte address is in `allow_keep_stock`, and an override
    also requires require-verified-ghidra for that table. Every override must be used. None = not enforced
    (library default).

    `undocumented` [undocumented.Item] (default: data/undocumented_calibration.csv) lists calibration the
    code reads that no definition names; an edit overlapping one aborts, with no override."""
    resolver = resolver or NullResolver()
    if policy not in POLICIES:
        raise im.PipelineAbort(f"unknown resolver policy {policy!r}")
    if edits.get("schema") != EDIT_SCHEMA:
        raise im.PipelineAbort(f"edit list schema must be {EDIT_SCHEMA!r}")

    stock = bytes(stock)
    stock_markers = im.assert_markers(stock, "stock")
    stock_sum = im.fa20sum16(stock)
    if stock_sum != im.SUM_TARGET:
        raise im.PipelineAbort(f"stock FA20Sum16 0x{stock_sum:04X} != 0x{im.SUM_TARGET:04X}")
    stock_corr = im.u16(stock, im.CORRECTION_ADDR)

    buf = bytearray(stock)
    declared: dict[int, int] = {}  # byte address -> bits the edit list may change
    edit_reports = []
    axis_ranges: dict[tuple[int, int], list[str]] = {}
    allow = set()
    for a in allow_keep_stock:
        if isinstance(a, bool) or not isinstance(a, int) or not 0 <= a < im.IMAGE_SIZE:
            raise im.PipelineAbort(f"keep-stock override {a!r} must be one byte address")
        allow.add(a)
    if allow and keep_stock is None:
        raise im.PipelineAbort("keep-stock overrides given but keep-stock cells are not enforced")
    overrides_used = []
    und_items = und.load() if undocumented is None else list(undocumented)
    fidx = und.FunctionIndex() if und_items else None
    for n, spec in enumerate(edits.get("edits", [])):
        entry = tmap.lookup(spec.get("table"), _parse_addr(spec.get("address")))
        axis = spec.get("axis")
        if axis is not None:
            entry = _axis_entry(entry, axis, spec, tmap, resolver)
            axis_ranges[entry.byte_range] = tmap.axis_users(entry.address)
        why = entry.editable_reason()
        if why:
            raise im.PipelineAbort(f"{entry.name}: {why}")
        static_guard(entry)
        regions = entry.regions()
        clash = und.overlapping(und_items, regions)
        if clash:
            raise im.PipelineAbort(
                f"{entry.name}: edit overlaps calibration that no definition names - "
                + "; ".join(f"{it.label()}: {it.role}; evidence: {it.evidence} (commit {it.commit})"
                            for it in clash)
                + ". Refused (no override): the definition does not describe these bytes")
        for s0, e0, m in regions:
            for a in range(s0, e0):
                if declared.get(a, 0) & m:
                    raise im.PipelineAbort(f"{entry.name}: bits 0x{declared[a] & m:02X} at 0x{a:06X} "
                                           "overlap an earlier edit (aliasing tables)")
        tier_entry = entry.row["_parent"] if axis is not None else entry
        verdict = resolver.verdict(tier_entry)
        extra, tier_note = table_policy(tier_entry) if table_policy else (None, "")
        applied = strictest(policy, extra)
        reason = gate(verdict, applied)
        if reason:
            raise im.PipelineAbort(f"{entry.name}: {reason}" + (f" [{tier_note}]" if tier_note else ""))
        units = spec.get("units", "eng")
        if units not in ("eng", "raw"):
            raise im.PipelineAbort(f"{entry.name}: units must be 'eng' or 'raw'")

        old = entry.read_raw(stock)  # stock read-back
        cells = []
        for idx, want in sorted(_targets(entry, spec).items()):
            if not 0 <= idx < entry.cells:
                raise im.PipelineAbort(f"{entry.name}: cell index {idx} out of range 0..{entry.cells - 1}")
            if units == "raw":
                if isinstance(want, bool) or not isinstance(want, int):
                    raise im.PipelineAbort(f"{entry.name}: raw value {want!r} must be an integer")
                raw, err = want, 0.0
            else:
                raw, err = entry.to_raw(float(want))
            entry.write_raw_cell(buf, idx, raw)
            cells.append({
                "index": idx,
                "address": f"0x{entry.cell_addr(idx):06X}",
                "requested": want, "requested_units": units,
                "old_raw": old[idx], "new_raw": raw,
                "old_eng": _eng_or_none(entry, old[idx]), "new_eng": _eng_or_none(entry, raw),
                "rounding_error_eng": err,
                "changed": raw != old[idx],
            })
        if axis is not None:
            _require_monotonic_axis(entry, old, entry.read_raw(buf))
        edit_overrides = []
        if keep_stock is not None:
            for s0, e0, _m in regions:
                for a in range(s0, e0):
                    d = stock[a] ^ buf[a]
                    hit = [lab for ks, ke, km, lab in keep_stock if ks <= a <= ke and d & km]
                    if not hit:
                        continue
                    if a not in allow:
                        raise im.PipelineAbort(
                            f"{entry.name}: 0x{a:06X} is a keep-stock cell (FLASH_DANGER_RANKING.md 2.1: "
                            f"{'; '.join(sorted(set(hit)))}); refused unless overridden with "
                            f"--allow-keep-stock 0x{a:06X}")
                    edit_overrides.append({"address": f"0x{a:06X}", "table": entry.name,
                                           "old": f"0x{stock[a]:02X}", "new": f"0x{buf[a]:02X}",
                                           "cells": sorted(set(hit))})
            if edit_overrides:
                applied = strictest(applied, POLICY_REQUIRE_GHIDRA)
                reason = gate(verdict, applied)
                if reason:
                    raise im.PipelineAbort(f"{entry.name}: keep-stock override needs {POLICY_REQUIRE_GHIDRA}: "
                                           f"{reason}")
                overrides_used.extend(edit_overrides)
        for s0, e0, m in regions:
            for a in range(s0, e0):
                declared[a] = declared.get(a, 0) | m
        edit_reports.append({
            "n": n, "table": entry.name, "axis": axis, "category": entry.category, "type": entry.type,
            "address": f"0x{entry.address:06X}",
            "range": [f"0x{entry.byte_range[0]:06X}", f"0x{entry.byte_range[1]:06X}"],
            "layout": entry.layout,
            "regions": [[f"0x{s0:06X}", f"0x{e0:06X}", f"0x{m:02X}"] for s0, e0, m in regions],
            "storagetype": entry.storagetype, "cells_in_table": entry.cells,
            "scaling_expression": entry.expression or "x", "units": entry.units,
            "resolver": {"status": verdict.status, "detail": verdict.detail, "source": verdict.source,
                         "decoders": verdict.decoders, "evidence": verdict.evidence},
            "policy_applied": applied, "danger_tier": tier_note, "keep_stock_overrides": edit_overrides,
            "evidence_note": verdict.evidence_note(),
            "shared_axis_note": _shared_axis_note(resolver, tier_entry),
            "undocumented_reader_note": und.shared_reader_note(
                getattr(resolver, "rows", {}).get((tier_entry.address, tier_entry.name)), und_items, fidx),
            "cells": cells,
        })

    unused = sorted(allow - {int(o["address"], 16) for o in overrides_used})
    if unused:
        raise im.PipelineAbort("keep-stock override(s) matched no changed keep-stock cell: " +
                               ", ".join(f"0x{a:06X}" for a in unused))

    if _mutate is not None:
        _mutate(buf)

    im.assert_markers(buf, "after edits")
    enforce_whitelist(stock, bytes(buf), declared, "after edits")

    new_corr = im.correction_word(buf)
    buf[im.CORRECTION_ADDR:im.CORRECTION_ADDR + 2] = new_corr.to_bytes(2, "big")

    out = bytes(buf)
    out_markers = im.assert_markers(out, "final")
    out_sum = im.fa20sum16(out)
    if out_sum != im.SUM_TARGET:
        raise im.PipelineAbort(f"final FA20Sum16 0x{out_sum:04X} != 0x{im.SUM_TARGET:04X}")
    changed = enforce_whitelist(stock, out, declared, "final")

    changed_ranges = []
    for s, e in group_ranges(changed):
        if s >= im.CORRECTION_ADDR:
            owners = ["FA20Sum16 correction word"]
        else:
            owners = {n for a in range(s, e) for n in tmap.owners(a, stock[a] ^ out[a])}
            for (s1, e1), users in axis_ranges.items():
                if s < e1 and s1 < e:
                    owners.update(users)
            owners = sorted(owners)
        changed_ranges.append({"start": f"0x{s:06X}", "end": f"0x{e:06X}", "bytes": e - s,
                               "old": stock[s:e].hex(), "new": out[s:e].hex(), "owners": owners})

    report = {
        "schema": REPORT_SCHEMA,
        "label": LABEL,
        "tool": TOOL_VERSION,
        "description": edits.get("description", ""),
        "stock": {"file": im.STOCK_FILENAME, "sha256": im.sha256(stock), "size": len(stock)},
        "output": {"sha256": im.sha256(out), "size": len(out), "file": None},
        "identical_to_stock": out == stock,
        "checksum": {
            "rule": "FA20Sum16: big-endian u16 sum over 0x6000-0x1FFFFF == 0x5AA5",
            "correction_addr": f"0x{im.CORRECTION_ADDR:06X}",
            "stock_word": f"0x{stock_corr:04X}", "new_word": f"0x{new_corr:04X}",
            "stock_sum": f"0x{stock_sum:04X}", "output_sum": f"0x{out_sum:04X}",
        },
        "markers": {"stock": stock_markers, "output": out_markers},
        "resolver": {"name": getattr(resolver, "name", type(resolver).__name__), "policy": policy,
                     "verdicts": {e["table"]: e["resolver"]["status"] for e in edit_reports}},
        "whitelist": [[f"0x{s:06X}", f"0x{e:06X}", f"0x{m:02X}"] for s, e, m in _runs(declared)]
                     + [[f"0x{im.CORRECTION_ADDR:06X}", f"0x{im.CORRECTION_ADDR + 2:06X}", "0xFF"]],
        "keep_stock": {"enforced": keep_stock is not None,
                       "overrides_given": [f"0x{a:06X}" for a in sorted(allow)],
                       "overrides_used": overrides_used},
        "changed_bytes": len(changed),
        "changed_ranges": changed_ranges,
        "edits": edit_reports,
        "validation": {
            "firmware_boot_check_0x000C54": "NOT RUN (harness workstream)",
            "descriptor_resolver": "NOT RUN (WS2 / S0, v2)",
            "on_vehicle": "NOT RUN (L0/L1)",
        },
    }
    if cvn_report:
        before, after = cvnmod.summary(stock), cvnmod.summary(out)
        report["cvn"] = {
            "note": "computed by the ECU at start-up, not stored in the image and not compared to a stored "
                    "value (static reading, CVN_NOTE.md); reported only. A changed CVN is visible to an "
                    "OBD mode 09 InfoType 06 request.",
            "stock": before, "output": after, "cvn_changed": before["cvn"] != after["cvn"],
        }
    return Result(out, report, declared)
