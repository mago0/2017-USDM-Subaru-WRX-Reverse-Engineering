"""Calibration the firmware reads that no definition names (data/undocumented_calibration.csv, written by
the harness thread). The pipeline refuses any edit whose bytes overlap one of these entries (no
override), and notes when an edited table's reader function also reads one of them.

CSV columns used: start, end (inclusive), storagetype, layout, reader, role, evidence, commit. A reader
of "see 0x<addr>" inherits the reader of that entry. Reader functions are the FUN_xxxxxxxx names in the
reader column.
"""
from __future__ import annotations

import bisect
import csv
import re
from dataclasses import dataclass
from pathlib import Path

from .image import PipelineAbort

LF = Path(__file__).resolve().parents[2]  # Findings/LF79103P
DEFAULT_CSV = LF / "data" / "undocumented_calibration.csv"
FUNCTIONS_CSV = LF / "data" / "functions.csv"
_FUN = re.compile(r"FUN_([0-9A-Fa-f]{8})")
_SEE = re.compile(r"^see (0x[0-9A-Fa-f]+)")


@dataclass(frozen=True)
class Item:
    start: int
    end: int  # inclusive
    layout: str
    role: str
    evidence: str
    commit: str
    readers: tuple[int, ...]  # reader function entry addresses

    def label(self) -> str:
        return f"undocumented 0x{self.start:05X}-0x{self.end:05X} ({self.layout})"


def load(path: Path = DEFAULT_CSV) -> list[Item]:
    path = Path(path)
    if not path.exists():
        raise PipelineAbort(f"{path.name} not found (undocumented calibration list)")
    with open(path, newline="") as f:
        rows = list(csv.DictReader(f))
    by_start = {int(r["start"], 16): r for r in rows}

    def readers(r, depth=0):
        m = _SEE.match(r["reader"].strip())
        if m and depth < 4:
            ref = by_start.get(int(m.group(1), 16))
            return readers(ref, depth + 1) if ref else ()
        return tuple(sorted({int(x, 16) for x in _FUN.findall(r["reader"])}))

    items = []
    for r in rows:
        s, e = int(r["start"], 16), int(r["end"], 16)
        if e < s:
            raise PipelineAbort(f"{path.name}: end 0x{e:X} before start 0x{s:X}")
        items.append(Item(s, e, r["layout"], r["role"], r["evidence"], r["commit"], readers(r)))
    return items


def overlapping(items: list[Item], regions) -> list[Item]:
    """Items that share at least one byte with any (start, end exclusive, mask) region."""
    return [it for it in items if any(s <= it.end and it.start < e for s, e, _ in regions)]


class FunctionIndex:
    """Containing-function lookup from data/functions.csv (entry addresses, sorted)."""

    def __init__(self, path: Path = FUNCTIONS_CSV):
        with open(path, newline="") as f:
            self.entries = sorted(int(r["address"], 16) for r in csv.DictReader(f))

    def containing(self, addr: int) -> int | None:
        i = bisect.bisect_right(self.entries, addr) - 1
        return self.entries[i] if i >= 0 else None


def _short(text: str, n: int = 60) -> str:
    text = text.strip()
    return text if len(text) <= n else text[:n].rsplit(" ", 1)[0] + " ..."


def shared_reader_note(row: dict | None, items: list[Item], fidx: FunctionIndex | None) -> str:
    """Note when a function that reads this defined table (S0 call_sites -> nearest preceding functions.csv
    entry) also reads an undocumented item. Empty when there is no S0 row, no call sites, or no shared reader."""
    if not row or fidx is None:
        return ""
    sites = [int(x, 16) for x in (row.get("call_sites") or "").split()]
    funcs = {f for f in (fidx.containing(a) for a in sites) if f is not None}
    hits = [(f, it) for it in items for f in it.readers if f in funcs]
    if not hits:
        return ""
    parts = sorted({f"FUN_{f:08X} also reads 0x{it.start:05X}-0x{it.end:05X} ({_short(it.role)})"
                    for f, it in hits})
    return ("reader shares undocumented calibration (data/undocumented_calibration.csv): " + "; ".join(parts)
            + ". Those bytes are not edited, so the reader combines the edited table with stock values")
