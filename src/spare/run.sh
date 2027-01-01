#!/bin/sh
# Build outside the repository, then the checks. One thread; each line under 9 minutes. sat.py needs python-sat
# (and uses the solver of src/pairs/big.py).
set -e
D="${SPARE_BUILD:-/tmp/spare_build}"; mkdir -p "$D"
cd "$(dirname "$0")"
g++ -O3 -march=native -o "$D/spare" spare.cpp
for n in $(seq 2 17); do echo -n "n=$n "; python3 all.py $n | "$D/spare" | tail -1; done
echo -n "n=18 "; python3 all.py 18 | "$D/spare" | tail -1            # about 5 minutes
python3 construct.py
for w in paths_small paths dclass stars cats random; do             # what spare gives up on is listed as OPEN
  python3 kill.py $w > "$D/$w.in"
  timeout 240 "$D/spare" 10 < "$D/$w.in" > "$D/$w.out" || true
  grep -c '^OPEN' "$D/$w.out" || true; tail -1 "$D/$w.out"
  # the rest by SAT; run again to go on where it stopped
  timeout 500 python3 sat.py "$D/$w.in" "$D/$w.out" 400 "$D/$w.done" | tail -3 || true
done
