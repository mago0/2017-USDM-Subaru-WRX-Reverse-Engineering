#!/usr/bin/env bash
# Gated fast-forward push of an S0 commit to ecu-findings-lf79103p (S0_DESCRIPTOR_RESOLVER.md, "Push gate").
#
# Usage (repo root, inside devbox):
#   Findings/LF79103P/tools/s0_gated_push.sh <commit>   commit = one S0 commit on top of the base it was tested on
#   Findings/LF79103P/tools/s0_gated_push.sh --self-test
# Preconditions: clean tracked worktree; build/s0_ci/stamp records a FULL (--ghidra) pass for the commit's tree
# (s0_ci.sh writes it). Rules:
#   - the commit may touch only S0 outputs, S0 tools/tests and the S0 / CAMPAIGN docs (S0_COMMIT_FILES);
#   - tip == commit's parent: push as is (mode full);
#   - tip moved and ANY file changed since the parent is an S0 input (S0_INPUTS): refuse - rebase and run the full
#     --ghidra CI on the exact new tree;
#   - tip moved and no S0 input changed: cherry-pick onto the tip, run the fast CI stages on that exact tree, push
#     (mode fast); repeated at most 3 times if the tip keeps moving.
# Each pushed commit carries an "S0-CI:" trailer naming the mode and trees; build/s0_push_log.txt logs every push.
set -uo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/../../.."
BR=ecu-findings-lf79103p

# Files that determine the S0 outputs or the Ghidra cross-check (audited 2026-12-02: Python open() audit hook over
# every S0 CI stage, plus subprocesses and the Ghidra stage). A change to any of them needs the full --ghidra run.
# Read only by fast stages, which re-run in fast mode: verify_findings.py (T2 / CI stage), write_pipeline/** (T12),
# data/open_questions_items.csv (only the plan_items column of s0_harness_requests.csv, whose freshness the fast
# run checks; not the verdicts, hence not the Ghidra evidence set).
S0_INPUTS=(
  '^2017_WRX_FA20DIT_6MTread_image\.bin$'
  '^Findings/LF79103P/data/functions\.csv$'
  '^Findings/LF79103P/LF79103P_table_map\.csv$'
  '^Findings/LF79103P/data/indirect_descriptor_refs\.csv$'
  '^Findings/LF79103P/data/s0_'
  '^Findings/LF79103P/tools/s0_'
  '^Findings/LF79103P/tools/test_s0_resolver\.py$'
  '^Findings/LF79103P/tools/cross_decode\.py$'
  '^Findings/LF79103P/emu/run_headless\.sh$'
  '^Findings/LF79103P/emu/ghidra_scripts/LF79(Listing|Import)\.java$'
  '^devbox\.(json|lock)$'
)
S0_COMMIT_FILES='^Findings/LF79103P/(data/s0_|tools/s0_|tools/test_s0_resolver\.py$|S0_DESCRIPTOR_RESOLVER\.md$|CAMPAIGN\.md$)'

is_s0_input() { local p; for p in "${S0_INPUTS[@]}"; do [[ "$1" =~ $p ]] && return 0; done; return 1; }

self_test() {
  local f=0 x
  for x in 2017_WRX_FA20DIT_6MTread_image.bin Findings/LF79103P/data/functions.csv \
           Findings/LF79103P/LF79103P_table_map.csv Findings/LF79103P/data/indirect_descriptor_refs.csv \
           Findings/LF79103P/data/s0_verdicts.csv \
           Findings/LF79103P/tools/s0_resolver.py Findings/LF79103P/tools/s0_gated_push.sh \
           Findings/LF79103P/tools/test_s0_resolver.py Findings/LF79103P/tools/cross_decode.py \
           Findings/LF79103P/emu/run_headless.sh Findings/LF79103P/emu/ghidra_scripts/LF79Listing.java \
           Findings/LF79103P/emu/ghidra_scripts/LF79Import.java devbox.json devbox.lock; do
    if is_s0_input "$x"; then echo "PASS input     $x"; else echo "FAIL input     $x"; f=$((f+1)); fi
  done
  for x in Findings/LF79103P/CAMPAIGN.md Findings/LF79103P/FLASH_DANGER_RANKING.md Findings/LF79103P/emu/README.md \
           Findings/LF79103P/emu/specs/film_g02.spec Findings/LF79103P/emu/ghidra_scripts/LF79Emu.java \
           Findings/LF79103P/tools/verify_findings.py Findings/LF79103P/tools/write_pipeline/pipeline.py \
           Findings/LF79103P/data/functions_removed_round3.csv Findings/LF79103P/data/harness_request_verdicts.csv \
           Findings/LF79103P/FINDINGS.md Findings/LF79103P/data/open_questions_items.csv \
           Findings/LF79103P/data/open_questions_status.csv Findings/LF79103P/LF79103P_table_map.md; do
    if is_s0_input "$x"; then echo "FAIL non-input $x"; f=$((f+1)); else echo "PASS non-input $x"; fi
  done
  # every S0 CI input seen by the audit must be classified: Python stages read only these tracked files
  for x in $(git ls-files 'Findings/LF79103P/tools/s0_*' 'Findings/LF79103P/data/s0_*'); do
    is_s0_input "$x" || { echo "FAIL unclassified S0 file $x"; f=$((f+1)); }
  done
  echo "gate self-test: $f failure(s)"; return $f
}

die() { echo "REFUSED: $*" >&2; exit 1; }
log() { echo "$(date -u +%Y-%m-%dT%H:%M:%SZ) $*" >> build/s0_push_log.txt; echo "$*"; }
stamp_ok() { [[ -f build/s0_ci/stamp ]] && [[ "$(cat build/s0_ci/stamp)" == "$(git rev-parse "$1^{tree}") $2" ]]; }

[[ "${1:-}" == "--self-test" ]] && { self_test; exit $?; }
[[ $# -eq 1 ]] || die "usage: $0 <commit> | --self-test"
C=$(git rev-parse --verify "$1^{commit}") || die "no such commit $1"
[[ -z "$(git status --porcelain --untracked-files=no)" ]] || die "tracked files modified"
P=$(git rev-parse "$C^")
bad=$(git diff --name-only "$P" "$C" | grep -v -E "$S0_COMMIT_FILES" || true)
[[ -z "$bad" ]] || die "commit touches files outside S0: $bad"
stamp_ok "$C" full || die "no full --ghidra CI stamp for tree $(git rev-parse "$C^{tree}") (run s0_ci.sh --ghidra on it)"
FULLTREE=$(git rev-parse "$C^{tree}")
MSG=$(git log -1 --format=%B "$C")
ORIG=$(git symbolic-ref -q --short HEAD || git rev-parse HEAD)
trap 'git checkout -q "$ORIG" 2>/dev/null; git branch -D -q s0-gp-tmp 2>/dev/null' EXIT
mode=full; notes=""
for attempt in 1 2 3; do
  git fetch -q origin || die "fetch failed"
  TIP=$(git rev-parse "origin/$BR")
  if [[ "$TIP" == "$P" ]]; then
    trailer="S0-CI: $mode; full --ghidra on tree $FULLTREE${notes:+; $notes}"
    PC=$(git commit-tree "$(git rev-parse "$C^{tree}")" -p "$P" -m "$MSG" -m "$trailer")
    git push origin "$PC:refs/heads/$BR" || die "push failed"
    log "pushed $PC onto $P mode=$mode tree=$(git rev-parse "$PC^{tree}") $notes"
    exit 0
  fi
  changed=$(git diff --name-only "$P" "$TIP")
  inp=$(for x in $changed; do is_s0_input "$x" && echo "$x"; done)
  [[ -z "$inp" ]] || die "S0 inputs changed on the tip since $P: $(echo $inp) - rebase and run s0_ci.sh --ghidra"
  git checkout -q -B s0-gp-tmp "$TIP" && git cherry-pick "$C" >/dev/null 2>&1 \
    || { git cherry-pick --abort 2>/dev/null; die "cherry-pick onto $TIP failed"; }
  [[ "$(git rev-parse HEAD^)" == "$TIP" ]] || die "cherry-pick did not land on $TIP"
  Findings/LF79103P/tools/s0_ci.sh > build/s0_gp_fast.txt 2>&1 || die "fast CI failed on $(git rev-parse HEAD): $(grep FAIL build/s0_gp_fast.txt | head -3)"
  stamp_ok HEAD fast || die "fast CI passed but did not stamp tree $(git rev-parse 'HEAD^{tree}')"
  notes="fast CI on tree $(git rev-parse 'HEAD^{tree}') after non-S0 changes since $P: $(echo $changed | tr ' ' ',')"
  mode=fast; C=$(git rev-parse HEAD); P=$TIP
done
die "tip kept moving (3 attempts)"
