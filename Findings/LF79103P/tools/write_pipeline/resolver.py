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

POLICY_WARN = "warn"                          # record the verdict, abort only on MISMATCH (library default)
POLICY_REQUIRE_VERIFIED = "require-verified"  # abort unless VERIFIED (CLI default)
POLICY_REQUIRE_GHIDRA = "require-verified-ghidra"  # VERIFIED and Ghidra cross-checked (WS2 advice for Tier 1/2)
POLICIES = (POLICY_WARN, POLICY_REQUIRE_VERIFIED, POLICY_REQUIRE_GHIDRA)


@dataclass(frozen=True)
class Verdict:
    status: str
    detail: str = ""
    source: str = ""
    decoders: str = ""  # S0 evidence, e.g. "own+capstone-hand+ghidra"; empty when not VERIFIED
    evidence: str = ""  # S0 evidence class (s0-m8+): "static+ghidra" | "emulator-only"; "" if absent

    @property
    def ghidra_checked(self) -> bool:
        """Static chain cross-checked in Ghidra. WS2's evidence column decides when present (only
        "static+ghidra" counts); older verdict files fall back to the decoders column."""
        if self.evidence:
            return self.evidence == "static+ghidra"
        return "ghidra" in self.decoders.split("+")

    @property
    def emulator_only(self) -> bool:
        """VERIFIED on emulator evidence without a Ghidra cross-check of the static chain."""
        if self.status != VERIFIED:
            return False
        if self.evidence:
            return self.evidence == "emulator-only"
        return "emulator" in self.decoders.split("+") and not self.ghidra_checked

    def evidence_note(self) -> str:
        """Report note for a VERIFIED table that require-verified accepts but require-verified-ghidra would not."""
        if self.status != VERIFIED or self.ghidra_checked:
            return ""
        if self.emulator_only:
            return ("S0 VERIFIED on emulator-only evidence (no Ghidra cross-check): accepted by require-verified, "
                    "not by require-verified-ghidra")
        return (f"S0 VERIFIED without a Ghidra cross-check (evidence {self.evidence or 'n/a'!r}, decoders "
                f"{self.decoders or 'none'!r}): accepted by require-verified, not by require-verified-ghidra")


class NullResolver:
    """No descriptor resolution: every table is NOT_CHECKED."""
    name = "none (v1: definition address + whitelist + stock read-back only)"

    def verdict(self, entry) -> Verdict:  # entry: tablemap.TableEntry
        return Verdict(NOT_CHECKED, "no descriptor resolver configured", self.name)


def strictest(*policies: str) -> str:
    """The strictest of the given policies (warn < require-verified < require-verified-ghidra)."""
    order = {POLICY_WARN: 0, POLICY_REQUIRE_VERIFIED: 1, POLICY_REQUIRE_GHIDRA: 2}
    return max((p for p in policies if p), key=lambda p: order[p])


def gate(verdict: Verdict, policy: str) -> str | None:
    """Return an abort reason, or None when the edit may proceed under this policy."""
    if verdict.status not in VERDICTS:
        return f"resolver returned unknown verdict {verdict.status!r}"
    if verdict.status == MISMATCH:
        return f"resolver verdict MISMATCH: {verdict.detail}"
    if policy in (POLICY_REQUIRE_VERIFIED, POLICY_REQUIRE_GHIDRA) and verdict.status != VERIFIED:
        return f"policy {policy} needs VERIFIED, got {verdict.status}: {verdict.detail}"
    if policy == POLICY_REQUIRE_GHIDRA and (verdict.emulator_only or not verdict.ghidra_checked):
        what = ("emulator-only evidence" if verdict.emulator_only else
                f"evidence {verdict.evidence or 'n/a'!r}, decoders {verdict.decoders or 'none'!r}")
        return f"policy {policy} needs a Ghidra cross-check, got {what}"
    return None


class S0CsvResolver:
    """WS2 / S0 verdicts from data/s0_verdicts.csv (written by tools/s0_resolver.py report).

    Rows are keyed by (storageaddress, name). The file must have been produced against the stock image
    (rom_sha256 column); a table with no row is UNRESOLVED. MISMATCH aborts under every policy;
    under `require-verified` anything but VERIFIED aborts; `require-verified-ghidra` also needs
    "ghidra" in the decoders column.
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

    def shared_axis_notes(self, entry) -> list[str]:
        """WS2 notes `ALSO_READ_WITH_AXIS:<addr> [(identical values)]`: the table is also read with a second
        copy of its axis that the definition does not name, so an axis edit would not reach that copy."""
        r = self.rows.get((entry.address, entry.name))
        if r is None:
            return []
        return [n.strip() for n in r.get("notes", "").split(";") if n.strip().startswith("ALSO_READ_WITH_AXIS")]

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
        return Verdict(status, detail, self.name, r.get("decoders", "") if status == VERIFIED else "",
                       r.get("evidence", "") if status == VERIFIED else "")
