#!/bin/sh
# The three full successes (graceful labellings, checked), then check.py on each. Build and output go to a temporary folder.
# Usage: sh run.sh [folder]      (under two minutes; step 7 has a time limit, so a slow machine may need a larger limit=)
here=$(cd "$(dirname "$0")" && pwd); out=${1:-$(mktemp -d)}; mkdir -p "$out"
g++ -O3 -o "$out/match" "$here/match.cpp" || exit 1
for f in "2000 2" "4000 1" "4000 2"; do
  MATCH="$out/match" OUT="$out" python3 -B "$here/plan.py" hublegs $f reopen=1 tau=0.2 limit=90
done
for f in "$out"/hublegs_*.txt; do python3 -B "$here/check.py" "$f"; done
