#!/usr/bin/env bash
# The book's only entry point for verification. Non-zero on any failure.
#   bash scripts/verify.sh
# Runs: gate selftest, number markers, number sources, gate, labs, both builds.
set -uo pipefail
cd "$(dirname "$0")/.." || exit 1

PY="env -u PYTHONPATH ${PYTHON:-python3}"
FAIL=0
FAILED=""

run() {
  local name="$1"; shift
  echo
  echo "== ${name} =="
  if "$@"; then return 0; fi
  echo "[FAIL] ${name}"
  FAIL=1
  FAILED="${FAILED}${name}; "
}

# The selftest runs first: a checker that has quietly stopped being able to fail reports
# success for every step after it.
run "gate selftest"   $PY scripts/gate.py --selftest
run "numbers selftest" $PY scripts/check-numbers.py --selftest
run "number markers"  $PY scripts/expand-numbers.py --check --quiet

COMPANION="${AGENT_HARNESS_EVAL:-../agent-harness-eval}"
if [ -d "$COMPANION" ]; then
  run "number sources" $PY scripts/check-numbers.py --quiet
else
  echo
  echo "== number sources == [SKIP] ${COMPANION} not checked out"
fi

run "gate" $PY scripts/gate.py --quiet
run "probe" $PY scripts/probe.py --quiet

# Labs are commands a chapter promises; their exit code is the only verdict.
for lab in labs/*/lab*.py; do
  [ -e "$lab" ] || continue
  run "lab $(dirname "$lab" | xargs basename)" $PY "$lab"
done

run "build" bash scripts/build.sh

echo
echo "== build assertions =="
assert() {
  if eval "$1"; then echo "ok   $2"; else echo "[FAIL] $2"; FAIL=1; FAILED="${FAILED}$2; "; fi
}
assert "test -f book/en/index.html && test -f book/zh/index.html" "both editions built"
assert "test -f book/index.html" "landing page written"
assert "grep -q 'theme/lang' book/en/01-a-flat-result/index.html" "en page loads the switcher"
assert "grep -q 'theme/lang' book/zh/01-a-flat-result/index.html" "zh page loads the switcher"
assert "grep -q 'CC BY-NC-SA' book/index.html && grep -q 'MIT' book/index.html" "landing page states both licences"
assert "test \"\$(ls book/en/*/index.html | wc -l)\" = \"\$(ls book/zh/*/index.html | wc -l)\"" "same page count in both builds"
assert "test \"\$(ls book/en/*/index.html | wc -l)\" = \"\$(ls src/en/*/index.md | wc -l)\"" "every en page reached the site"
assert "test \"\$(ls book/zh/*/index.html | wc -l)\" = \"\$(ls src/zh/*/index.md | wc -l)\"" "every zh page reached the site"
assert "grep -q '63.5' book/en/01-a-flat-result/index.html" "chapter 1 carries an expanded number"
assert "test -f book/en/progress.html && test -f book/zh/progress.html" "progress page in both builds"
assert "grep -q '01-a-flat-result' book/en/progress.html && grep -q '01-a-flat-result' book/zh/progress.html" "progress table links the pages"
assert "grep -q 'id=\"fig-01\"' book/en/04-measurement/index.html && grep -q 'id=\"fig-01\"' book/zh/04-measurement/index.html" "figures expand to inline SVG in both editions"
assert "grep -q 'doi.org/10.1007/BF02295996' book/en/10-testing-and-power/index.html && grep -q 'doi.org/10.1007/BF02295996' book/zh/10-testing-and-power/index.html" "footnotes render the full citation in both editions"

echo
if [ "$FAIL" -ne 0 ]; then
  echo "verify: FAILED -> ${FAILED}"
  exit 1
fi
echo "verify: all checks passed"
