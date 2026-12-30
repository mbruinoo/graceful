#!/bin/sh
# Reader B's own checks for notes/proofs/klnk_B_30dec.md. g++ and python3 only; one thread; at most about 2 GB of memory.
cd "$(dirname "$0")" || exit 1
T=$(mktemp -d); trap 'rm -rf "$T"' EXIT
g++ -O2 -std=c++17 -o "$T/whole" whole.cpp && g++ -O2 -std=c++17 -o "$T/lemma" lemma.cpp || exit 1
bad=0
ok()   { out=$("$@" 2>&1); r=$?; echo "$out"; [ $r = 0 ] || bad=1; }
must_fail() { out=$("$@" 2>&1); r=$?; if [ $r = 0 ]; then echo "CONTROL PASSED (wrong): $*"; bad=1; else echo "control fails as it should: $* -> $out" | tail -n 1; fi; }
echo "== constants"; ok python3 sizes.py
echo "== Theorem 3 on whole trees at the theorem's size (Sigma min(t_r,k) >= 5Wk, fewer than Wk inner nodes)"
for a in "6 sums star" "6 diff giant" "7 sums path" "7 diff random" "8 sums path" "8 sums random" "8 diff star" \
         "9 sums corepath" "11 diff binary" "16 sums path" "2x2x2 sums random"; do ok "$T/whole" $a 1 1; done
echo "== smaller trees (1/100 of the size; the lemma's hypotheses are not all met), other groups"
for a in "3x3 sums random" "3x3x3 sums random" "2x2x2x2 sums path" "27 diff random" "12 diff binary"; do ok "$T/whole" $a 0.01 1; done
echo "== controls for the whole trees"
must_fail "$T/whole" 7 diff random 0.01 1 noC1
must_fail "$T/whole" 7 sums random 0.01 1 noC2
must_fail "$T/whole" 7 diff random 0.01 1 noC2
must_fail "$T/whole" 7 diff random 0.01 1 nohall
must_fail "$T/whole" 3x3 sums random 0.01 1 nohall
echo "== the matching lemma alone, at its own constants"
for a in "p:100003:3 1" "p:100003:3 2" "two:16 1" "p:1000003:6 1"; do ok "$T/lemma" $a; done
echo "== controls for the lemma"
must_fail "$T/lemma" p:100003:3 1 nosupply
must_fail "$T/lemma" two:16 1 nosupply
must_fail "$T/lemma" two:16 1 nospread
if [ $bad = 0 ]; then echo "ALL PASSED"; else echo "SOMETHING FAILED"; exit 1; fi
