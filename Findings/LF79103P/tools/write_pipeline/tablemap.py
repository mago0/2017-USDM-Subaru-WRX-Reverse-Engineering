"""Table lookup in LF79103P_table_map.csv, cell layout, and engineering-unit <-> raw conversion.

Layouts: plain (contiguous whole-byte cells), bitwise (BitwiseSwitch, one bit) and dtcpair
(masked DTC enable / fail-safe pair); see TableEntry.layout.

Scaling expressions come from the definition (`scaling_expression`, raw -> engineering, variable x).
They are evaluated with a small AST whitelist (numbers, x, + - * /, unary +/-, parentheses);
anything else is refused. Engineering -> raw is solved numerically by bisection over the integer
range of the storage type, so non-linear expressions (e.g. 3763.2/(256+x)) work as long as the
expression is monotonic over that range.
"""
from __future__ import annotations

import ast
import re
import csv
import struct
from dataclasses import dataclass
from pathlib import Path

from .image import PipelineAbort

STORAGE = {
    # name: (struct code, width, min, max)
    "uint8": ("B", 1, 0, 0xFF),
    "int8": ("b", 1, -0x80, 0x7F),
    "uint16": ("H", 2, 0, 0xFFFF),
    "int16": ("h", 2, -0x8000, 0x7FFF),
    "uint32": ("I", 4, 0, 0xFFFFFFFF),
    "int32": ("i", 4, -0x80000000, 0x7FFFFFFF),
}

_ALLOWED_BINOPS = (ast.Add, ast.Sub, ast.Mult, ast.Div)
_ALLOWED_UNARY = (ast.UAdd, ast.USub)


def _compile_expr(expr: str):
    try:
        tree = ast.parse(expr, mode="eval")
    except SyntaxError as e:
        raise PipelineAbort(f"cannot parse scaling expression {expr!r}: {e}") from None

    def ev(node, x):
        if isinstance(node, ast.Expression):
            return ev(node.body, x)
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)) \
                and not isinstance(node.value, bool):
            return float(node.value)
        if isinstance(node, ast.Name) and node.id == "x":
            return float(x)
        if isinstance(node, ast.BinOp) and isinstance(node.op, _ALLOWED_BINOPS):
            a, b = ev(node.left, x), ev(node.right, x)
            if isinstance(node.op, ast.Add):
                return a + b
            if isinstance(node.op, ast.Sub):
                return a - b
            if isinstance(node.op, ast.Mult):
                return a * b
            if b == 0:
                raise PipelineAbort(f"scaling {expr!r} is undefined (division by zero) at raw {x}")
            return a / b
        if isinstance(node, ast.UnaryOp) and isinstance(node.op, _ALLOWED_UNARY):
            v = ev(node.operand, x)
            return -v if isinstance(node.op, ast.USub) else v
        raise PipelineAbort(f"scaling expression {expr!r} uses an unsupported construct "
                            f"({type(node).__name__})")

    def f(x):
        return ev(tree, x)

    for node in ast.walk(tree):  # validate constructs up front, independent of x
        if not isinstance(node, (ast.Expression, ast.Constant, ast.Name, ast.BinOp, ast.UnaryOp,
                                 ast.Load) + _ALLOWED_BINOPS + _ALLOWED_UNARY):
            raise PipelineAbort(f"scaling expression {expr!r} uses an unsupported construct "
                                f"({type(node).__name__})")
        if isinstance(node, ast.Name) and node.id != "x":
            raise PipelineAbort(f"scaling expression {expr!r} uses unknown name {node.id!r}")
    return f


@dataclass(frozen=True)
class TableEntry:
    name: str
    category: str
    type: str
    storagetype: str
    address: int
    sizex: int
    sizey: int
    expression: str
    units: str
    mask: str
    skipcells: str
    endian: str
    row: dict

    @property
    def cells(self) -> int:
        if self.type == "BitwiseSwitch":
            return 1
        if self.type == "1D":
            return 1
        if self.type == "2D":
            return max(self.sizey, self.sizex, 1)
        if self.type == "3D":
            return self.sizex * self.sizey
        return 0

    # --- layout ---------------------------------------------------------------------
    # Three layouts:
    #   plain   : cells contiguous at address + i * width, whole bytes.
    #   bitwise : BitwiseSwitch, one bit of one byte; the bit comes from the CSV's
    #             axis_y_label "bit N: ..." (the def's <bit position="N">).
    #   dtcpair : 3D uint8, sizex=2 sizey=1, single-byte mask, skipCells. In the defs every such
    #             table is swapxy="true", so RomRaider (Table3D.populateTable) places cell 1 at
    #             address + (1 + skipCells) bytes: the DTC-enable bitmap (0x4CA70) and the fail-safe
    #             bitmap (0x632F0 = 0x4CA70 + 0x16880). The CSV does not carry swapxy, so this
    #             layout is accepted only for exactly that shape.
    @property
    def layout(self) -> str:
        if self.type == "BitwiseSwitch":
            return "bitwise"
        if self.mask or self.skipcells:
            return "dtcpair"
        return "plain"

    @property
    def width(self) -> int:
        return 1 if self.layout == "bitwise" else STORAGE[self.storagetype][1]

    @property
    def field_mask(self) -> int:
        """Bit mask of the edited field inside each cell's byte(s); full width for plain tables."""
        if self.layout == "bitwise":
            return 1 << self.bit_position
        if self.layout == "dtcpair":
            return int(self.mask, 16)
        return (1 << (8 * self.width)) - 1

    @property
    def bit_position(self) -> int:
        m = _BIT_LABEL.match(self.row.get("axis_y_label", "") if self.row else "")
        if not m:
            raise PipelineAbort(f"{self.name}: cannot read the bit position from "
                                f"axis_y_label {self.row.get('axis_y_label')!r}")
        return int(m.group(1))

    def cell_addr(self, index: int) -> int:
        if self.layout == "dtcpair":
            return self.address + index * (1 + int(self.skipcells))
        return self.address + index * self.width

    def regions(self) -> list[tuple[int, int, int]]:
        """(start, end, byte mask) per cell: the only bits this table may change."""
        if self.layout == "plain":
            return [(self.address, self.address + self.cells * self.width, 0xFF)]
        return [(self.cell_addr(i), self.cell_addr(i) + 1, self.field_mask) for i in range(self.cells)]

    @property
    def byte_range(self) -> tuple[int, int]:
        r = self.regions()
        return min(s for s, _, _ in r), max(e for _, e, _ in r)

    def raw_limits(self) -> tuple[int, int]:
        if self.layout == "plain":
            return STORAGE[self.storagetype][2], STORAGE[self.storagetype][3]
        m = self.field_mask
        return 0, m >> _lowest_bit(m)

    def editable_reason(self) -> str | None:
        """None when this version can edit this table, else why not."""
        if self.endian not in ("big", ""):
            return f"endian {self.endian!r} is not supported"
        if self.layout == "bitwise":
            if self.storagetype != "bit":
                return f"BitwiseSwitch with storage type {self.storagetype!r} is not supported"
            try:
                bit = self.bit_position
            except PipelineAbort as e:
                return str(e)
            if not 0 <= bit <= 7:
                return f"bit position {bit} outside one byte"
            return None
        if self.type not in ("1D", "2D", "3D"):
            return f"type {self.type} is not supported"
        if self.storagetype not in STORAGE:
            return f"storage type {self.storagetype!r} is not supported"
        if self.layout == "dtcpair":
            ok = (self.type == "3D" and self.storagetype == "uint8" and self.sizex == 2
                  and self.sizey == 1 and self.mask and self.skipcells.isdigit())
            if not ok:
                return ("masked/skipCells table outside the supported shape "
                        "(3D uint8, sizex=2, sizey=1, mask, skipCells)")
            try:
                m = int(self.mask, 16)
            except ValueError:
                return f"mask {self.mask!r} is not hex"
            if not 0 < m <= 0xFF:
                return f"mask {self.mask!r} is not a one-byte mask"
        if self.cells <= 0:
            return "table has no cells"
        return None

    # --- raw access ---------------------------------------------------------------
    def read_raw(self, data) -> list[int]:
        if self.layout == "plain":
            code = STORAGE[self.storagetype][0]
            return list(struct.unpack_from(f">{self.cells}{code}", data, self.address))
        m = self.field_mask
        return [(data[self.cell_addr(i)] & m) >> _lowest_bit(m) for i in range(self.cells)]

    def write_raw_cell(self, buf: bytearray, index: int, raw: int) -> None:
        if not 0 <= index < self.cells:
            raise PipelineAbort(f"{self.name}: cell index {index} out of range 0..{self.cells - 1}")
        lo, hi = self.raw_limits()
        if not lo <= raw <= hi:
            raise PipelineAbort(f"{self.name}: raw value {raw} outside range {lo}..{hi} (not clamped)")
        if self.layout == "plain":
            struct.pack_into(f">{STORAGE[self.storagetype][0]}", buf, self.cell_addr(index), raw)
            return
        m, a = self.field_mask, self.cell_addr(index)
        buf[a] = (buf[a] & ~m & 0xFF) | ((raw << _lowest_bit(m)) & m)

    # --- scaling ------------------------------------------------------------------
    def to_eng(self, raw: int) -> float:
        return _compile_expr(self.expression or "x")(raw)

    def to_raw(self, value: float) -> tuple[int, float]:
        """Nearest raw for an engineering value. Returns (raw, rounding error in eng units)."""
        f = _compile_expr(self.expression or "x")
        lo, hi = self.raw_limits()
        lo, hi = _defined_domain(f, lo, hi)
        _require_monotonic(self, f, lo, hi)
        increasing = f(hi) > f(lo)
        a, b = lo, hi
        # bisection: a = largest raw with f(raw) on the low side of value
        while b - a > 1:
            m = (a + b) // 2
            fm = f(m)
            if (fm <= value) if increasing else (fm >= value):
                a = m
            else:
                b = m
        raw = min((a, b), key=lambda r: (abs(f(r) - value), r))
        err = f(raw) - value
        # out of range when the error is more than half a step to the nearest neighbor
        nb = [f(r) for r in (raw - 1, raw + 1) if lo <= r <= hi]
        half_step = max(abs(v - f(raw)) for v in nb) / 2
        if abs(err) > half_step * (1 + 1e-9) + 1e-12:
            raise PipelineAbort(f"{self.name}: {value} {self.units} outside representable range "
                                f"{min(f(lo), f(hi)):g}..{max(f(lo), f(hi)):g} (not clamped)")
        return raw, err


_BIT_LABEL = re.compile(r"^bit (\d+):")


def _lowest_bit(m: int) -> int:
    return (m & -m).bit_length() - 1


def _defined_domain(f, lo: int, hi: int) -> tuple[int, int]:
    """Drop a pole at either end of the raw range (e.g. 14.7*32768/x at raw 0)."""
    for _ in range(2):
        try:
            f(lo)
        except PipelineAbort:
            lo += 1
        try:
            f(hi)
        except PipelineAbort:
            hi -= 1
    return lo, hi


def _require_monotonic(entry: TableEntry, f, lo: int, hi: int) -> None:
    n = 512
    pts = sorted({lo + (hi - lo) * i // n for i in range(n + 1)})
    try:
        vals = [f(p) for p in pts]
    except PipelineAbort as e:
        raise PipelineAbort(f"{entry.name}: scaling {entry.expression!r} is not strictly monotonic "
                            f"over {entry.storagetype} ({e}); use raw values") from None
    inc = all(b > a for a, b in zip(vals, vals[1:]))
    dec = all(b < a for a, b in zip(vals, vals[1:]))
    if not (inc or dec):
        raise PipelineAbort(f"{entry.name}: scaling {entry.expression!r} is not strictly monotonic "
                            f"over {entry.storagetype}; use raw values")


def _parse_int(s: str, default: int = 0) -> int:
    s = (s or "").strip()
    return int(s, 0) if s else default


class TableMap:
    def __init__(self, csv_path: Path):
        self.path = Path(csv_path)
        with open(self.path, newline="") as f:
            rows = list(csv.DictReader(f))
        self.entries: list[TableEntry] = []
        for r in rows:
            self.entries.append(TableEntry(
                name=r["name"], category=r["category"], type=r["type"],
                storagetype=r["storagetype"], address=_parse_int(r["storageaddress"]),
                sizex=_parse_int(r["sizex"]), sizey=_parse_int(r["sizey"]),
                expression=r["scaling_expression"].strip(), units=r["scaling_units"],
                mask=r["mask"].strip(), skipcells=r["skipCells"].strip(),
                endian=r["endian"].strip(), row=r))
        self.by_name = {e.name: e for e in self.entries}
        if len(self.by_name) != len(self.entries):
            raise PipelineAbort("table map has duplicate names; name lookup would be ambiguous")

    def lookup(self, name: str | None = None, address: int | None = None) -> TableEntry:
        if name is not None:
            e = self.by_name.get(name)
            if e is None:
                raise PipelineAbort(f"no table named {name!r} in {self.path.name}")
            if address is not None and address != e.address:
                raise PipelineAbort(f"{name!r}: declared address 0x{address:X} != map 0x{e.address:X}")
            return e
        if address is None:
            raise PipelineAbort("edit names neither a table nor an address")
        hits = [e for e in self.entries if e.address == address]
        if len(hits) != 1:
            raise PipelineAbort(f"address 0x{address:X} matches {len(hits)} tables "
                                f"({[h.name for h in hits]}); name the table explicitly")
        return hits[0]

    def axis_ref(self, entry: "TableEntry", axis: str) -> tuple[int, int]:
        """(address, points) of a table's axis from the CSV ('x' -> axis_x_address/sizex, 'y' -> y)."""
        key, n = ("axis_x_address", entry.sizex) if axis == "x" else ("axis_y_address", entry.sizey)
        a = (entry.row.get(key) or "").strip()
        if not a:
            raise PipelineAbort(f"{entry.name}: no {axis} axis address in the table map")
        if n <= 0:
            raise PipelineAbort(f"{entry.name}: {axis} axis has no size in the table map")
        return int(a, 16), n

    def axis_users(self, addr: int) -> list[str]:
        """'<table> [axis x|y]' for every table whose CSV axis starts at addr (axes can be shared)."""
        out = []
        for e in self.entries:
            for ax, key in (("x", "axis_x_address"), ("y", "axis_y_address")):
                a = (e.row.get(key) or "").strip()
                if a and int(a, 16) == addr:
                    out.append(f"{e.name} [axis {ax}]")
        return out

    def owners(self, addr: int, bits: int = 0xFF) -> list[str]:
        """Names of every table that owns any of `bits` at addr (tables can overlap)."""
        out = []
        for e in self.entries:
            if e.editable_reason() is not None:
                continue
            if any(s <= addr < t and m & bits for s, t, m in e.regions()):
                out.append(e.name)
        return out
