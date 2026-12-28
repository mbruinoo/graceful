#!/bin/sh
# Referee on reader B (lobsters, every node): own programs. Needs g++, python3, python-sat.
#   sh run.sh         short sizes, about 25 minutes on 4 cores
#   FULL=1 sh run.sh  the sizes in the report, about 2 hours on 4 cores
set -e
cd "$(dirname "$0")"
OUT=$(mktemp -d)
export PYTHONDONTWRITEBYTECODE=1 LSLIB="$OUT/ls.so"
g++ -O3 -shared -fPIC -o "$OUT/ls.so" ls.cpp
g++ -O2 -o "$OUT/cuts" cuts.cpp
g++ -O2 -o "$OUT/rules" rules.cpp
if [ -n "$FULL" ]; then C=1200000; R=11; T1=300; A=100; B=55; G=50; E=24; S=200; else C=100000; R=9; T1=40; A=4; B=4; G=4; E=4; S=30; fi
echo "== Rules 1-3";          "$OUT/rules" $R
echo "== Cut lemma";          for s in 2 3 4 5; do "$OUT/cuts" $C $s > "$OUT/cuts$s" & done; wait; cat "$OUT"/cuts[2-5]
echo "== excluded and labeller"; timeout 600 python3 -u test_basic.py
echo "== Theorem 1, labellings"; for s in 11 12 13 14; do python3 -u th1.py $T1 $s > "$OUT/a$s" & done; wait; grep -h -E "DONE|FAIL" "$OUT"/a1? | cut -c1-200
echo "== Theorem 1, sizes";      python3 -u sizes1.py 3 $S
echo "== Theorem 2, labellings"
python3 -u th2.py a $A 21 > "$OUT/b1" & python3 -u th2.py b $B 22 > "$OUT/b2" & python3 -u th2.py G $G 23 > "$OUT/b3" & python3 -u th2.py edge $E 31 > "$OUT/b4" & wait
grep -h -E "DONE|FAIL|Error|piece failed|VERIFY" "$OUT"/b? | cut -c1-300
echo "== Proposition 3 and section 7"; python3 -u prop3.py
echo "== Row a";                 python3 -u rowa.py
rm -rf "$OUT"
