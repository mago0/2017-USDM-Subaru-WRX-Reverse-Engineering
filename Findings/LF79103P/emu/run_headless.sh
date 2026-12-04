#!/usr/bin/env bash
# Hash-guarded wrapper around Ghidra analyzeHeadless for the LF79103P harness.
# Read-only against the ROM: the image is hashed before and after every run, and the run
# fails if the hash is not the stock LF79103P value. Ghidra imports a copy into its project.
#
# Usage (inside `devbox shell` or via `devbox run --`):
#   emu/run_headless.sh import                 # create project, import ROM, seed functions
#   emu/run_headless.sh script <Name.java> [args...]   # run a script against the imported program (read-only)
#   emu/run_headless.sh script-rw <Name.java> [args...] # same, saving changes to the Ghidra project
#                                                       # (project only; the ROM file is never written)
set -euo pipefail
STOCK=815a18b51a38e90e8af8c1dabbf6cfeeb3e989ffe5c566f4bb68e7b95b9d9dab
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO="$(cd "$HERE/../../.." && pwd)"
ROM="${ROM:-$REPO/2017_WRX_FA20DIT_6MTread_image.bin}"
PROJ_DIR="${PROJ_DIR:-$REPO/build/ghidra}"
PROJ=LF79103P
PROG="$(basename "$ROM")"
: "${GHIDRA_HOME:?run inside devbox shell (GHIDRA_HOME unset)}"
AH="$GHIDRA_HOME/support/analyzeHeadless"

check_hash() {
  local h; h="$(sha256sum "$ROM" | cut -d' ' -f1)"
  if [[ "$h" != "$STOCK" ]]; then echo "ROM hash mismatch ($1): $h" >&2; exit 2; fi
}

check_hash before
mkdir -p "$PROJ_DIR"
LOG="$(mktemp)"
trap 'rm -f "$LOG"' EXIT
# analyzeHeadless exits 0 even when a script fails to compile or throws; scan its log instead.
run_ah() {
  "$AH" "$@" 2>&1 | tee "$LOG"
  if grep -qE 'SCRIPT ERROR|GhidraScriptLoadException|Exception in thread' "$LOG"; then
    echo "Ghidra script failed (see log above)" >&2; exit 3
  fi
}
case "${1:-}" in
  import)
    rm -rf "$PROJ_DIR/$PROJ.gpr" "$PROJ_DIR/$PROJ.rep"
    run_ah "$PROJ_DIR" "$PROJ" -import "$ROM" \
      -processor SuperH:BE:32:SH-2A -cspec default \
      -loader BinaryLoader -loader-baseAddr 0x0 \
      -noanalysis -scriptPath "$HERE/ghidra_scripts" \
      -postScript LF79Import.java "$HERE/../data/functions.csv" "$STOCK"
    ;;
  script)
    shift; s="$1"; shift
    run_ah "$PROJ_DIR" "$PROJ" -process "$PROG" -noanalysis -readOnly \
      -scriptPath "$HERE/ghidra_scripts" -postScript "$s" "$@"
    ;;
  script-rw)
    shift; s="$1"; shift
    run_ah "$PROJ_DIR" "$PROJ" -process "$PROG" -noanalysis \
      -scriptPath "$HERE/ghidra_scripts" -postScript "$s" "$@"
    ;;
  *) echo "usage: $0 import | script <Name.java> [args...] | script-rw <Name.java> [args...]" >&2; exit 64 ;;
esac
check_hash after
