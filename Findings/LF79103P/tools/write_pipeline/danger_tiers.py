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
  RAM addresses (>= 0x200000) are ignored. Usage: python3 -m write_pipeline.danger_tiers [--write]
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


def render(rows: list[list[str]]) -> str:
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(HEADER)
    w.writerows(rows)
    return buf.getvalue()


def load(path: Path = OUT) -> dict[tuple[int, str], int]:
    """(address, name) -> tier for every Tier 1/2 table."""
    with open(path, newline="") as f:
        return {(int(r["storageaddress"], 16), r["name"]): int(r["tier"]) for r in csv.DictReader(f)}


def main(argv=None) -> int:
    argv = sys.argv[1:] if argv is None else argv
    text = render(derive())
    if "--write" in argv:
        OUT.write_text(text)
        print(f"wrote {OUT.relative_to(REPO_ROOT).as_posix()} ({text.count(chr(10)) - 1} tables)")
        return 0
    same = OUT.exists() and OUT.read_text() == text
    print("danger_tiers.csv is " + ("up to date" if same else "OUT OF DATE (run with --write)"))
    return 0 if same else 1


if __name__ == "__main__":
    sys.exit(main())
