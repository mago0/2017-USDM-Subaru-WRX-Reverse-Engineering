#!/usr/bin/env bash
# Regenerate OPEN_QUESTIONS_PLAN.md and data/open_questions_*.csv reproducibly.
#
# Usage (repo root):  devbox run -- Findings/LF79103P/tools/regen_open_questions.sh [--check]
#   --check  regenerate into build/open_questions_check and fail if the committed files differ (no file changed)
#
# Clones Jengacat/subaru-dit-defs read-only into build/subaru-dit-defs (gitignored scratch; nothing is pushed or
# posted upstream), checks out the pinned commit, verifies it, and runs tools/gen_open_questions.py. Item statuses
# come from data/open_questions_status.csv. Never edit the generated files by hand.
set -euo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/../../.."
PIN=2d82d0fa164a6461a0635e6d75b152d88c2e3ef9
URL=https://github.com/Jengacat/subaru-dit-defs.git
DEFS=build/subaru-dit-defs
OUT=Findings/LF79103P
CHECK=0
for a in "$@"; do case "$a" in --check) CHECK=1 ;; *) echo "unknown option $a" >&2; exit 64 ;; esac; done

mkdir -p build
if [[ ! -d "$DEFS/.git" ]]; then
  git clone --quiet --no-checkout "$URL" "$DEFS"
fi
if ! git -C "$DEFS" cat-file -e "$PIN^{commit}" 2>/dev/null; then
  git -C "$DEFS" fetch --quiet origin
fi
git -C "$DEFS" checkout --quiet --detach "$PIN"
[[ "$(git -C "$DEFS" rev-parse HEAD)" == "$PIN" ]] || { echo "defs checkout is not at $PIN" >&2; exit 1; }
[[ -z "$(git -C "$DEFS" status --porcelain)" ]] || { echo "$DEFS has local changes; remove it and re-run" >&2; exit 1; }

if (( CHECK )); then
  T=build/open_questions_check
  rm -rf "$T"; mkdir -p "$T/data"
  cp "$OUT/data/open_questions_status.csv" "$T/data/"
  python3 "$OUT/tools/gen_open_questions.py" "$DEFS" "$T" > /dev/null
  rc=0
  for f in OPEN_QUESTIONS_PLAN.md data/open_questions_items.csv data/open_questions_appendix.csv; do
    if cmp -s "$T/$f" "$OUT/$f"; then echo "current $f"; else echo "STALE $f"; rc=1; fi
  done
  exit $rc
fi
python3 "$OUT/tools/gen_open_questions.py" "$DEFS" "$OUT" > /dev/null
echo "regenerated from subaru-dit-defs ${PIN:0:7}"
