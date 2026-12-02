"""Hook for the WS2 / S0 descriptor resolver.

v1 ships only NullResolver (every table NOT_CHECKED). The S0 resolver (branch
ws/descriptor-resolver) should provide an object with the same `verdict(entry)` method; the
pipeline policy then decides whether anything other than VERIFIED aborts.
"""
from __future__ import annotations

from dataclasses import dataclass

VERIFIED = "VERIFIED"
MISMATCH = "MISMATCH"
UNRESOLVED = "UNRESOLVED"
NOT_CHECKED = "NOT_CHECKED"
VERDICTS = (VERIFIED, MISMATCH, UNRESOLVED, NOT_CHECKED)

POLICY_WARN = "warn"                        # v1 default: record the verdict, abort only on MISMATCH
POLICY_REQUIRE_VERIFIED = "require-verified"  # v2 target: abort unless VERIFIED
POLICIES = (POLICY_WARN, POLICY_REQUIRE_VERIFIED)


@dataclass(frozen=True)
class Verdict:
    status: str
    detail: str = ""
    source: str = ""


class NullResolver:
    """No descriptor resolution: every table is NOT_CHECKED."""
    name = "none (v1: definition address + whitelist + stock read-back only)"

    def verdict(self, entry) -> Verdict:  # entry: tablemap.TableEntry
        return Verdict(NOT_CHECKED, "no descriptor resolver configured", self.name)


def gate(verdict: Verdict, policy: str) -> str | None:
    """Return an abort reason, or None when the edit may proceed under this policy."""
    if verdict.status not in VERDICTS:
        return f"resolver returned unknown verdict {verdict.status!r}"
    if verdict.status == MISMATCH:
        return f"resolver verdict MISMATCH: {verdict.detail}"
    if policy == POLICY_REQUIRE_VERIFIED and verdict.status != VERIFIED:
        return f"policy {policy} needs VERIFIED, got {verdict.status}: {verdict.detail}"
    return None


class S0CsvResolver:
    """WS2 / S0 verdicts from data/s0_verdicts.csv (written by tools/s0_resolver.py report).

    Rows are keyed by (storageaddress, name). The file must have been produced against the stock image
    (rom_sha256 column); a table with no row is UNRESOLVED. MISMATCH aborts under every policy;
    under `require-verified` anything but VERIFIED aborts.
    """

    def __init__(self, path, expected_sha256: str):
        import csv
        from pathlib import Path
        self.path = Path(path)
        if not self.path.exists():
            from .image import PipelineAbort
            raise PipelineAbort(f"S0 verdict file {self.path.name} not found")
        with open(self.path, newline="") as f:
            rows = list(csv.DictReader(f))
        shas = {r.get("rom_sha256", "") for r in rows}
        if shas != {expected_sha256}:
            from .image import PipelineAbort
            raise PipelineAbort(f"S0 verdict file {self.path.name} was not produced against the stock image "
                                f"(rom_sha256 values: {sorted(shas)[:3]})")
        self.version = ",".join(sorted({r.get("resolver", "") for r in rows}))
        self.name = f"S0 descriptor resolver ({self.version}, {self.path.name})"
        self.rows = {(int(r["storageaddress"], 16), r["name"]): r for r in rows}
        self.counts = {}
        for r in rows:
            self.counts[r["verdict"]] = self.counts.get(r["verdict"], 0) + 1
        # axis address -> {(n, type)} from the S0 descriptors (same directory, s0_descriptors.csv)
        self.axes: dict[int, set] = {}
        desc = self.path.with_name("s0_descriptors.csv")
        if desc.exists():
            with open(desc, newline="") as f:
                for d in csv.DictReader(f):
                    for ax, n, t in (("x_axis", "nx", "x_axis_type"), ("y_axis", "ny", "y_axis_type")):
                        if d.get(ax) and d.get(n) and d.get(t) and int(d[ax], 16):
                            self.axes.setdefault(int(d[ax], 16), set()).add((int(d[n]), d[t]))

    def axis_type(self, addr: int, n: int) -> str | None:
        """Storage type of an axis at addr with n points, when every S0 descriptor agrees; else None."""
        seen = self.axes.get(addr, set())
        types = {t for k, t in seen if k == n}
        if len(types) == 1 and all(k == n for k, _ in seen):
            return types.pop()
        return None

    def verdict(self, entry) -> Verdict:
        r = self.rows.get((entry.address, entry.name))
        if r is None:
            return Verdict(UNRESOLVED, "no row in the S0 verdict file", self.name)
        status = r["verdict"]
        if status not in (VERIFIED, MISMATCH, UNRESOLVED):
            status = UNRESOLVED
        detail = "; ".join(x for x in (r.get("reasons", ""), r.get("decoders", ""),
                                       f"descriptors {r['descriptors']}" if r.get("descriptors") else "") if x)
        return Verdict(status, detail, self.name)
