#!/usr/bin/env sh
# CI-style test run for the LF79103P write pipeline. Exits non-zero on any failure.
# Also re-runs verify_findings.py, which must stay at 0 failures, and checks (through WS2's s0_ci.sh)
# that the committed S0 outputs are current. Run under devbox (Capstone); WP_SKIP_S0_CI=1 skips that stage.
set -eu
export PYTHONDONTWRITEBYTECODE=1
here=$(cd "$(dirname "$0")" && pwd)
root=$(cd "$here/../../../.." && pwd)
cd "$root"
mkdir -p build
python3 "$here/tests/test_write_pipeline.py"
python3 -B "$here/tests/test_verify_read.py"
# S0 outputs WS1 consumes must be current (runs WS2's s0_ci.sh, ~5 min; WP_SKIP_S0_CI=1 skips)
python3 "$here/tests/test_s0_freshness.py"
python3 Findings/LF79103P/tools/verify_findings.py 2017_WRX_FA20DIT_6MTread_image.bin > build/verify_findings.out 2>&1 || {
  grep '^FAIL' build/verify_findings.out; echo "verify_findings.py: FAIL"; exit 1; }
echo "verify_findings.py: $(grep -c '^PASS' build/verify_findings.out) PASS, $(grep -c '^FAIL' build/verify_findings.out || true) FAIL"
sha256sum 2017_WRX_FA20DIT_6MTread_image.bin | grep -q '^815a18b51a38e90e8af8c1dabbf6cfeeb3e989ffe5c566f4bb68e7b95b9d9dab ' \
  && echo "stock sha256 OK" || { echo "STOCK SHA256 CHANGED"; exit 1; }
