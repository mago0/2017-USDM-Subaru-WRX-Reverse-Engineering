#!/usr/bin/env bash
# CI-style regression runner for the S0 descriptor resolver (WS2). Read-only against the ROM.
#
# Usage (repo root):
#   devbox run -- Findings/LF79103P/tools/s0_ci.sh            # fast: hash, suites, freshness of committed outputs
#   devbox run -- Findings/LF79103P/tools/s0_ci.sh --ghidra   # also re-run the Ghidra cross-check (M5) and check
#                                                             # that data/s0_crosscheck*.csv are current
#   ... --update                                              # regenerate the committed outputs instead of failing
#                                                             # on staleness (then review the diff and commit)
# Environment: PROJ_DIR for the Ghidra project (needed when the checkout path has a component starting with '.').
# Exit status 0 only if every stage passes. Scratch output goes to build/s0_ci (untracked).
set -uo pipefail
cd "$(dirname "${BASH_SOURCE[0]}")/../../.."
export PYTHONDONTWRITEBYTECODE=1
STOCK=815a18b51a38e90e8af8c1dabbf6cfeeb3e989ffe5c566f4bb68e7b95b9d9dab
ROM=2017_WRX_FA20DIT_6MTread_image.bin
T=Findings/LF79103P/tools
D=Findings/LF79103P/data
OUT=build/s0_ci
GHIDRA=0; UPDATE=0
for a in "$@"; do
  case "$a" in --ghidra) GHIDRA=1 ;; --update) UPDATE=1 ;; *) echo "unknown option $a" >&2; exit 64 ;; esac
done
mkdir -p "$OUT"
fails=0
rm -f "$OUT/stamp"
CLEAN0="$(git status --porcelain --untracked-files=no)"
stage() { printf '== %s\n' "$1"; }
ok() { printf 'PASS %s\n' "$1"; }
bad() { printf 'FAIL %s\n' "$1"; fails=$((fails + 1)); }
hash_ok() { [[ "$(sha256sum "$ROM" | cut -d' ' -f1)" == "$STOCK" ]]; }
fresh() {   # fresh <generated> <committed>
  if cmp -s "$1" "$2"; then ok "$2 is current"
  elif (( UPDATE )); then cp "$1" "$2"; ok "$2 regenerated (--update)"
  else bad "$2 is stale (re-run with --update, review, commit)"; fi
}

stage "ROM hash (before)"
hash_ok && ok "stock SHA-256" || { bad "ROM hash is not the stock LF79103P value"; exit 1; }

stage "toolchain"
python3 -c 'import capstone' 2>/dev/null && ok "capstone available (devbox)" || bad "capstone missing: run under devbox"

stage "verify_findings.py"
python3 $T/verify_findings.py > "$OUT/verify_findings.txt" 2>&1 && ok "$(tail -1 "$OUT/verify_findings.txt")" \
  || bad "verify_findings.py: $(tail -1 "$OUT/verify_findings.txt")"

stage "routine proposals (s0_propose.py --csv)"
cp $D/s0_routines.csv "$OUT/s0_routines.committed.csv"
python3 $T/s0_propose.py --csv > "$OUT/propose.txt" 2>&1 || bad "s0_propose.py failed"
cp $D/s0_routines.csv "$OUT/s0_routines.csv"
cp "$OUT/s0_routines.committed.csv" $D/s0_routines.csv
fresh "$OUT/s0_routines.csv" $D/s0_routines.csv

if (( GHIDRA )); then
  stage "Ghidra cross-check (M5)"
  python3 $T/s0_crosscheck.py ranges "$OUT/xcheck_ranges.txt" > "$OUT/xcheck_ranges.log" 2>&1 \
    || bad "s0_crosscheck.py ranges"
  if [[ ! -d "${PROJ_DIR:-build/ghidra}/LF79103P.rep" ]]; then
    Findings/LF79103P/emu/run_headless.sh import > "$OUT/ghidra_import.log" 2>&1 || bad "Ghidra import"
  fi
  Findings/LF79103P/emu/run_headless.sh script LF79Listing.java "$PWD/$OUT/xcheck.tsv" \
    $(cat "$OUT/xcheck_ranges.txt") > "$OUT/ghidra_listing.log" 2>&1 || bad "Ghidra listing"
  for f in s0_crosscheck.csv s0_crosscheck_routines.csv; do cp $D/$f "$OUT/$f.committed"; done
  if python3 $T/s0_crosscheck.py compare "$OUT/xcheck.tsv" > "$OUT/xcheck.txt" 2>&1; then
    ok "$(head -1 "$OUT/xcheck.txt")"; ok "$(sed -n 2p "$OUT/xcheck.txt")"
  else
    bad "cross-check disagreements: $(head -3 "$OUT/xcheck.txt" | tr '\n' ' ')"
  fi
  for f in s0_crosscheck.csv s0_crosscheck_routines.csv; do
    cp $D/$f "$OUT/$f"; cp "$OUT/$f.committed" $D/$f; fresh "$OUT/$f" $D/$f
  done
fi

stage "resolver outputs (s0_resolver.py report)"
python3 $T/s0_resolver.py report --out "$OUT/report" > "$OUT/report.txt" 2>&1 && ok "$(cat "$OUT/report.txt")" \
  || bad "s0_resolver.py report failed"
for f in s0_verdicts s0_descriptors s0_references s0_harness_requests s0_endpoints; do
  fresh "$OUT/report/$f.csv" $D/$f.csv
done

stage "false functions.csv entries (s0_false_entries.py)"
python3 $T/s0_false_entries.py --out "$OUT/s0_false_entries.csv" > "$OUT/false_entries.txt" 2>&1 \
  && ok "$(cat "$OUT/false_entries.txt" | sed "s#$OUT/##")" || bad "s0_false_entries.py failed"
fresh "$OUT/s0_false_entries.csv" $D/s0_false_entries.csv

stage "test_s0_resolver.py"
python3 $T/test_s0_resolver.py > "$OUT/tests.txt" 2>&1 && ok "$(tail -1 "$OUT/tests.txt")" \
  || { bad "test_s0_resolver.py: $(grep '^FAIL' "$OUT/tests.txt" | head -5 | tr '\n' ' ')"; }
grep '^INFO' "$OUT/tests.txt" || true

stage "flow_reach return regression tests"
python3 $T/test_flow_reach.py > "$OUT/flow_reach_tests.txt" 2>&1 && ok "$(tail -1 "$OUT/flow_reach_tests.txt")" \
  || { bad "test_flow_reach.py failed"; cat "$OUT/flow_reach_tests.txt"; }

stage "push gate self-test (s0_gated_push.sh --self-test)"
$T/s0_gated_push.sh --self-test > "$OUT/gate_selftest.txt" 2>&1 && ok "$(tail -1 "$OUT/gate_selftest.txt")" \
  || bad "s0_gated_push.sh self-test: $(grep FAIL "$OUT/gate_selftest.txt" | head -3 | tr '\n' ' ')"

stage "workspace hygiene"
junk="$(git status --porcelain --untracked-files=all -- Findings | grep -E '__pycache__|\.pyc$' || true)"
[[ -z "$junk" ]] && ok "no bytecode left in Findings/" || bad "bytecode left behind: $junk"

stage "ROM hash (after)"
hash_ok && ok "stock SHA-256 unchanged" || bad "ROM hash changed"

echo
if (( fails )); then echo "S0 CI: $fails failure(s)"; exit 1; fi
# stamp: this exact committed tree passed (only when nothing tracked was modified before or during the run)
if [[ -z "$CLEAN0" && -z "$(git status --porcelain --untracked-files=no)" ]]; then
  echo "$(git rev-parse 'HEAD^{tree}') $( (( GHIDRA )) && echo full || echo fast)" > "$OUT/stamp"
  echo "stamp: $(cat "$OUT/stamp")"
else
  echo "no stamp: tracked files were modified (commit first, then re-run to stamp the tree)"
fi
echo "S0 CI: all stages passed"
