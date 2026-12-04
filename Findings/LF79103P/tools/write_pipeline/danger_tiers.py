"""Machine-readable Tier 1/2 table list derived from FLASH_DANGER_RANKING.md.

FLASH_DANGER_RANKING.md is the human source of truth. This module derives data/danger_tiers.csv from it,
so the CLI can apply the stricter S0 policy to Tier 1/2 tables. The test suite re-derives the file and
fails when the committed copy drifts from the ranking document.

Derivation (conservative: when unsure, a table is included):
  - §1 (Tier 1) and §2 (Tier 2) table rows: plan item IDs (D-nn / G-nn / U-nn) in the "Cluster" cell are
    resolved through data/open_questions_items.csv (table name + address); flash addresses and address
    ranges (`0xA`-`0xB`, inclusive) in the same cell select every table that owns a byte there.
    U-06 ("DTC [Fail-Safe] switches (all codes)") selects every DTC enable/fail-safe table.
  - §2.1 (protection-carrying cells, Tier 2): every flash address or range in the "Cells" column selects
    every table that owns a byte there, plus every address in data/failsafe_protected_cells.csv (the full
    list the section points to).
  RAM addresses (>= 0x200000) are ignored. Also derives data/keep_stock_cells.csv (§2.1 byte/bit spans; see derive_keep_stock()).
Usage: python3 -m write_pipeline.danger_tiers [--write]
"""
from __future__ import annotations

import csv
import io
import re
import sys
from pathlib import Path

from .output import DEFAULT_TABLE_MAP, REPO_ROOT
from .tablemap import TableMap

LF = REPO_ROOT / "Findings" / "LF79103P"
RANKING = LF / "FLASH_DANGER_RANKING.md"
ITEMS = LF / "data" / "open_questions_items.csv"
PROTECTED = LF / "data" / "failsafe_protected_cells.csv"
OUT = LF / "data" / "danger_tiers.csv"
HEADER = ["storageaddress", "name", "tier", "refs"]
KEEP_OUT = LF / "data" / "keep_stock_cells.csv"
KEEP_HEADER = ["start", "end", "mask", "ref", "label"]

_HEX = r"0x[0-9A-Fa-f]+"
_RANGE = re.compile(rf"`({_HEX})`?\s*[-–]\s*`?({_HEX})`")
_ADDR = re.compile(rf"`({_HEX})`")
_ITEM = re.compile(r"\b([DGU]-\d\d)\b")
ALL_DTC_ITEMS = {"U-06"}


def _sections(text: str) -> dict[str, list[str]]:
    """Table rows of §1, §2 and §2.1, keyed by section number."""
    out, cur = {}, None
    for line in text.splitlines():
        m = re.match(r"^#{2,3} (\d+(?:\.\d+)?)\.? ", line)
        if m:
            cur = m.group(1)
            continue
        if cur in ("1", "2", "2.1") and line.startswith("|") and not re.match(r"^\|[-\s|]+\|$", line):
            out.setdefault(cur, []).append(line)
    for k in out:
        out[k] = out[k][1:]  # drop the header row
    return out


def _cells(line: str) -> list[str]:
    return [c.strip() for c in line.strip().strip("|").split("|")]


def _flash_spans(cell: str) -> list[tuple[int, int]]:
    cell = re.sub(rf"\bmask\s*`{_HEX}`", "", cell)  # mask values are not addresses
    spans = []
    for a, b in _RANGE.findall(cell):
        spans.append((int(a, 16), int(b, 16)))
    rest = _RANGE.sub("", cell)
    for a in _ADDR.findall(rest):
        spans.append((int(a, 16), int(a, 16)))
    return [(a, b) for a, b in spans if b < 0x200000]


def _protected_spans(field: str) -> list[tuple[int, int]]:
    """Byte spans in a failsafe_protected_cells.csv address field: `0xA`, `0xA..0xB`, `0xA/0xB mask ..`,
    `0xA bit5`. Mask and bit values are not addresses."""
    field = re.sub(rf"\b(mask|bit)\s*{_HEX}(\.\.{_HEX})?", "", field)
    spans = []
    for part in field.split("/"):
        m = re.search(rf"({_HEX})\s*\.\.\s*({_HEX})", part)
        if m:
            spans.append((int(m.group(1), 16), int(m.group(2), 16)))
        else:
            spans += [(int(a, 16), int(a, 16)) for a in re.findall(_HEX, part)]
    return spans


def derive(ranking_text: str | None = None) -> list[list[str]]:
    text = ranking_text if ranking_text is not None else RANKING.read_text()
    tmap = TableMap(DEFAULT_TABLE_MAP)
    with open(ITEMS, newline="") as f:
        items = {r["id"]: r for r in csv.DictReader(f)}
    hits: dict[tuple[int, str], dict] = {}

    def add(entry, tier: int, ref: str):
        k = (entry.address, entry.name)
        h = hits.setdefault(k, {"tier": tier, "refs": set()})
        h["tier"] = min(h["tier"], tier)
        h["refs"].add(ref)

    def add_span(a: int, b: int, tier: int, ref: str):
        names = {n for x in range(a, b + 1) for n in tmap.owners(x)}
        names |= {e.name for e in tmap.entries if a <= e.address <= b}
        for n in names:
            add(tmap.by_name[n], tier, ref)
        return len(names)

    secs = _sections(text)
    for sec, tier in (("1", 1), ("2", 2)):
        for line in secs.get(sec, []):
            c = _cells(line)
            num, cluster_cell = c[0], c[1]
            m = re.search(r"\*\*([A-Z0-9_]+)\*\*", cluster_cell)
            ref = f"s{sec} #{num} {m.group(1) if m else '?'}"
            n = 0
            for item in _ITEM.findall(cluster_cell):
                if item in ALL_DTC_ITEMS:
                    for e in tmap.entries:
                        if e.layout == "dtcpair":
                            add(e, tier, ref)
                            n += 1
                    continue
                row = items.get(item)
                if row is None:
                    raise ValueError(f"{ref}: plan item {item} not in {ITEMS.name}")
                e = tmap.by_name.get(row["table"])
                if e is not None:
                    add(e, tier, ref)
                    n += 1
                elif row.get("addr"):
                    n += add_span(int(row["addr"], 16), int(row["addr"], 16), tier, ref)
            for a, b in _flash_spans(cluster_cell):
                n += add_span(a, b, tier, ref)
            if n == 0:
                raise ValueError(f"{ref}: no table derived from the ranking row")
    for i, line in enumerate(secs.get("2.1", []), 1):
        ref = f"s2.1 row {i}"
        n = sum(add_span(a, b, 2, ref) for a, b in _flash_spans(_cells(line)[0]))
        if n == 0:
            raise ValueError(f"{ref}: no table derived from the protected-cells row")
    with open(PROTECTED, newline="") as f:
        for r in csv.DictReader(f):
            for a, b in _protected_spans(r["address"]):
                add_span(a, b, 2, f"s2.1 {PROTECTED.name}")
    rows = []
    for (addr, name), h in sorted(hits.items()):
        rows.append([f"0x{addr:06X}", name, str(h["tier"]), "; ".join(sorted(h["refs"]))])
    return rows


def render(rows: list[list[str]], header: list[str] = HEADER) -> str:
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(header)
    w.writerows(rows)
    return buf.getvalue()


def _protected_masked(field: str) -> list[tuple[int, int, int]]:
    """(start, end inclusive, bit mask) from a failsafe_protected_cells.csv address field."""
    mask = 0xFF
    m = re.search(rf"\bmask\s*({_HEX})(?:\s*\.\.\s*({_HEX}))?", field)
    if m:
        lo = int(m.group(1), 16)
        hi = int(m.group(2), 16) if m.group(2) else lo
        mask = 0
        b = lo
        while b <= hi:
            mask |= b
            b <<= 1
    m = re.search(r"\bbit\s*(\d)", field)
    if m:
        mask = 1 << int(m.group(1))
    return [(a, b, mask) for a, b in _protected_spans(field)]


def derive_keep_stock(ranking_text: str | None = None) -> list[list[str]]:
    """Byte/bit spans of FLASH_DANGER_RANKING.md §2.1 ("keep stock") cells.

    Source of bit precision: data/failsafe_protected_cells.csv (the full list §2.1 points to). A single
    address that starts a table covers the whole table. §2.1 rows that give no mask or bit add their
    addresses and ranges as whole bytes; every flash address in §2.1 must be covered, else ValueError."""
    text = ranking_text if ranking_text is not None else RANKING.read_text()
    tmap = TableMap(DEFAULT_TABLE_MAP)
    starts = {}
    for e in tmap.entries:
        if e.editable_reason() is None and e.layout == "plain":
            starts.setdefault(e.address, e.byte_range[1] - 1)
    spans: dict[tuple[int, int, int], set] = {}

    def add(a, b, m, ref, label):
        if a == b and m == 0xFF and a in starts:
            b = starts[a]
        spans.setdefault((a, b, m), set()).add((ref, label))

    with open(PROTECTED, newline="") as f:
        for r in csv.DictReader(f):
            for a, b, m in _protected_masked(r["address"]):
                if a < 0x200000:
                    add(a, b, m, PROTECTED.name, r["name"])
    rows = _sections(text).get("2.1", [])
    for i, line in enumerate(rows, 1):
        cell = _cells(line)[0]
        doc = _flash_spans(cell)
        if not re.search(r"\b(mask|bit)\b", cell):
            for a, b in doc:
                add(a, b, 0xFF, f"s2.1 row {i}", "")
        for a, b in doc:
            for x in (a, b):
                if not any(s <= x <= e for s, e, _ in spans):
                    raise ValueError(f"s2.1 row {i}: 0x{x:X} not covered by any keep-stock span")
    out = []
    for (a, b, m), refs in sorted(spans.items()):
        out.append([f"0x{a:06X}", f"0x{b:06X}", f"0x{m:02X}", "; ".join(sorted({r for r, _ in refs})),
                    "; ".join(sorted({lab for _, lab in refs if lab}))])
    return out


def load_keep_stock(path: Path = KEEP_OUT) -> list[tuple[int, int, int, str]]:
    """[(start, end inclusive, mask, label)] of keep-stock cells."""
    with open(path, newline="") as f:
        return [(int(r["start"], 16), int(r["end"], 16), int(r["mask"], 16), r["label"] or r["ref"])
                for r in csv.DictReader(f)]


def load(path: Path = OUT) -> dict[tuple[int, str], int]:
    """(address, name) -> tier for every Tier 1/2 table."""
    with open(path, newline="") as f:
        return {(int(r["storageaddress"], 16), r["name"]): int(r["tier"]) for r in csv.DictReader(f)}


def main(argv=None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    outs = ((OUT, render(derive())), (KEEP_OUT, render(derive_keep_stock(), KEEP_HEADER)))
    rc = 0
    for path, text in outs:
        name = path.relative_to(REPO_ROOT).as_posix()
        if "--write" in argv:
            path.write_text(text)
            print(f"wrote {name} ({text.count(chr(10)) - 1} rows)")
            continue
        same = path.exists() and path.read_text() == text
        print(f"{name} is " + ("up to date" if same else "OUT OF DATE (run with --write)"))
        rc |= 0 if same else 1
    return rc


if __name__ == "__main__":
    sys.exit(main())
