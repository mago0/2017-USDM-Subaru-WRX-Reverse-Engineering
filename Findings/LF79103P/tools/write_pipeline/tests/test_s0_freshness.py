"""WS1 check that the S0 outputs it consumes are current: runs WS2's own tools/s0_ci.sh (fast mode) and
requires its freshness lines for data/s0_verdicts.csv and data/s0_descriptors.csv to PASS.

WS1 does not re-implement the resolver; s0_ci.sh regenerates the outputs under build/s0_ci and compares
them with the committed files. Takes about 5 minutes. Skips, with a message, when s0_ci.sh is absent, when
Capstone is not importable (not inside devbox), or when WP_SKIP_S0_CI=1. Exit 0 = pass or skip, 1 = fail.

Run: devbox run -- python3 Findings/LF79103P/tools/write_pipeline/tests/test_s0_freshness.py
"""
from __future__ import annotations

import importlib.util
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[5]
S0_CI = REPO / "Findings" / "LF79103P" / "tools" / "s0_ci.sh"
CONSUMED = ("Findings/LF79103P/data/s0_verdicts.csv", "Findings/LF79103P/data/s0_descriptors.csv")


def skip_reason() -> str | None:
    if os.environ.get("WP_SKIP_S0_CI") == "1":
        return "WP_SKIP_S0_CI=1"
    if not S0_CI.exists():
        return "tools/s0_ci.sh not found (WS2 not on this branch)"
    if shutil.which("bash") is None:
        return "bash not available"
    if importlib.util.find_spec("capstone") is None:
        return "capstone not importable; run under devbox"
    return None


def check(output: str) -> list[str]:
    """Problems for WS1 in s0_ci.sh output; empty when both consumed files are reported current."""
    problems = []
    for f in CONSUMED:
        if re.search(rf"^PASS {re.escape(f)} is current$", output, re.M):
            continue
        if re.search(rf"^FAIL {re.escape(f)} is stale", output, re.M):
            problems.append(f"{f} is stale versus a fresh S0 run (WS2: s0_ci.sh --update, review, commit)")
        else:
            problems.append(f"{f}: no freshness result in s0_ci.sh output")
    return problems


def main() -> int:
    why = skip_reason()
    if why:
        print(f"SKIP s0 freshness (WS2 s0_ci.sh): {why}")
        return 0
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    try:
        p = subprocess.run(["bash", str(S0_CI)], cwd=REPO, env=env, capture_output=True, text=True, timeout=1800)
    except subprocess.TimeoutExpired:
        print("FAIL s0 freshness: s0_ci.sh timed out after 30 minutes")
        return 1
    out = p.stdout + p.stderr
    problems = check(out)
    other = [l for l in out.splitlines() if l.startswith("FAIL ") and not any(f in l for f in CONSUMED)]
    for line in other:
        print(f"INFO WS2 s0_ci.sh (not a WS1 input): {line}")
    if problems:
        for pr in problems:
            print(f"FAIL s0 freshness: {pr}")
        return 1
    print(f"PASS s0 freshness: {', '.join(Path(f).name for f in CONSUMED)} current per WS2 s0_ci.sh "
          f"(s0_ci exit {p.returncode})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
