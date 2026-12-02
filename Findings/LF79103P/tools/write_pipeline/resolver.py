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
