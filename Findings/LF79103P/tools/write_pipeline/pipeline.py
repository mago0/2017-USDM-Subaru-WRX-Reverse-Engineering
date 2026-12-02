"""Edit list -> edited in-memory copy -> whitelist -> checksum -> markers -> report.

The stock bytes passed in are never mutated; all edits go to a bytearray copy. Every failure
raises PipelineAbort before anything is written.
"""
from __future__ import annotations

from dataclasses import dataclass, field

from . import image as im
from .resolver import NullResolver, POLICIES, POLICY_WARN, gate
from .tablemap import TableMap, TableEntry

LABEL = "NOT VALIDATED FOR FLASHING"
TOOL_VERSION = "write_pipeline v1"
EDIT_SCHEMA = "lf79-write-pipeline-edits/1"
REPORT_SCHEMA = "lf79-write-pipeline-report/1"


@dataclass
class Result:
    output: bytes
    report: dict
    whitelist: list = field(default_factory=list)


def _overlaps(a: tuple[int, int], b: tuple[int, int]) -> bool:
    return a[0] < b[1] and b[0] < a[1]


def static_guard(entry: TableEntry) -> None:
    """Refuse a declared range outside the image or over a protected region."""
    s, e = entry.byte_range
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


def enforce_whitelist(stock: bytes, out: bytes, ranges: list[tuple[int, int]], stage: str) -> list[int]:
    """Every byte that differs from stock must lie in a declared range or the correction word."""
    allowed = list(ranges) + [(im.CORRECTION_ADDR, im.CORRECTION_ADDR + 2)]
    changed = diff_addrs(stock, out)
    bad = [a for a in changed if not any(s <= a < e for s, e in allowed)]
    if bad:
        shown = ", ".join(f"0x{a:06X}" for a in bad[:8])
        raise im.PipelineAbort(f"[{stage}] {len(bad)} changed byte(s) outside the whitelist: {shown}"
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
        _mutate=None) -> Result:
    """Apply an edit list to a copy of stock. `_mutate` is a test-only fault-injection hook."""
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
    declared: list[tuple[int, int]] = []
    edit_reports = []
    for n, spec in enumerate(edits.get("edits", [])):
        entry = tmap.lookup(spec.get("table"), _parse_addr(spec.get("address")))
        why = entry.editable_reason()
        if why:
            raise im.PipelineAbort(f"{entry.name}: {why}")
        static_guard(entry)
        rng = entry.byte_range
        for other in declared:
            if _overlaps(rng, other):
                raise im.PipelineAbort(f"{entry.name}: range overlaps an earlier edit "
                                       f"0x{other[0]:X}-0x{other[1]:X} (aliasing tables)")
        verdict = resolver.verdict(entry)
        reason = gate(verdict, policy)
        if reason:
            raise im.PipelineAbort(f"{entry.name}: {reason}")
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
                "address": f"0x{entry.address + idx * entry.width:06X}",
                "requested": want, "requested_units": units,
                "old_raw": old[idx], "new_raw": raw,
                "old_eng": _eng_or_none(entry, old[idx]), "new_eng": _eng_or_none(entry, raw),
                "rounding_error_eng": err,
                "changed": raw != old[idx],
            })
        declared.append(rng)
        edit_reports.append({
            "n": n, "table": entry.name, "category": entry.category, "type": entry.type,
            "address": f"0x{entry.address:06X}",
            "range": [f"0x{rng[0]:06X}", f"0x{rng[1]:06X}"],
            "storagetype": entry.storagetype, "cells_in_table": entry.cells,
            "scaling_expression": entry.expression or "x", "units": entry.units,
            "resolver": {"status": verdict.status, "detail": verdict.detail, "source": verdict.source},
            "cells": cells,
        })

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
        owners = ["FA20Sum16 correction word"] if s >= im.CORRECTION_ADDR else tmap.owners(s)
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
        "resolver": {"name": getattr(resolver, "name", type(resolver).__name__), "policy": policy},
        "whitelist": [[f"0x{s:06X}", f"0x{e:06X}"] for s, e in declared]
                     + [[f"0x{im.CORRECTION_ADDR:06X}", f"0x{im.CORRECTION_ADDR + 2:06X}"]],
        "changed_bytes": len(changed),
        "changed_ranges": changed_ranges,
        "edits": edit_reports,
        "validation": {
            "firmware_boot_check_0x000C54": "NOT RUN (harness workstream)",
            "descriptor_resolver": "NOT RUN (WS2 / S0, v2)",
            "on_vehicle": "NOT RUN (L0/L1)",
        },
    }
    return Result(out, report, declared)
