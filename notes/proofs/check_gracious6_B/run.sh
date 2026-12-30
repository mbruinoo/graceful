#!/bin/sh
# Reader B's check of "every tree is 6-gracious".  sh notes/proofs/check_gracious6_B/run.sh   (about 2 minutes, at most 4 threads)
# Needs g++ and python3, nothing else.  Prints "ALL PASSED" only if every check passed and every control failed as it should.
cd "$(dirname "$0")" || exit 2
D=$(mktemp -d); export PYTHONDONTWRITEBYTECODE=1
C=../../../src/gracious
g++ -O3 -o "$D/avoid" avoid.cpp || exit 2
no() { echo "FAILED: $1"; touch "$D/failed"; }
echo "--- half (A): every labelling, from the definition"
python3 cert.py 6 short_k6.jsonl || no "short list"
for k in 2 3 4 5 6; do python3 cert.py $k $C/cert_k$k.jsonl.gz || no "certificate $k"; done
python3 controls.py A 6 short_k6.jsonl || no "controls A"
echo "--- half (B): the written proof, step by step, short list only"
python3 steps.py short_k6.jsonl > "$D/steps" || no steps; cat "$D/steps"
echo "--- half (B) again, by the closure (all rooted trees without a piece); short list, then the authors' lists"
python3 prep.py 6 short_k6.jsonl "$D/s"; "$D/avoid" "$D/s" 2>/dev/null | tee "$D/o"; grep -q '^largest: 10 edges' "$D/o" || no "closure, short list"
for k in 2 3 4 5 6; do python3 prep.py $k $C/cert_k$k.jsonl.gz "$D/t$k"; "$D/avoid" "$D/t$k" 2>/dev/null > "$D/o$k"; echo "k=$k $(tail -1 "$D/o$k")"; done
grep -q '^largest: 10 edges' "$D/o6" || no "closure, certificate 6"
python3 small.py 6 short_k6.jsonl 10 > "$D/small" || no small; tail -9 "$D/small"
echo "--- the induction run on trees; the closure against plain search; controls"
python3 putback.py 6 short_k6.jsonl small 12 > "$D/p1" 2>&1 || no "putback small" &
python3 putback.py 6 short_k6.jsonl random 1 40 > "$D/p2" 2>&1 || no "putback random" &
python3 putback.py 6 $C/cert_k6.jsonl.gz random 2 40 > "$D/p3" 2>&1 || no "putback random, certificate" &
python3 compare.py 6 $C/cert_k6.jsonl.gz "$D/avoid" 1 40 > "$D/p4" 2>&1 || no compare &
wait
python3 compare.py 6 $C/cert_k6.jsonl.gz "$D/avoid" 2 40 control > "$D/p5" 2>&1 || no "compare control" &
python3 putback.py 6 short_k6.jsonl stars 3 20 > "$D/p6" 2>&1 || no "putback stars" &
wait
for i in 1 2 3; do python3 controls.py B short_k6.jsonl "$D/avoid" $i 3 > "$D/q$i" 2>&1 || no "controls B" & done
wait
cat "$D"/p? "$D"/q?
if [ -e "$D/failed" ]; then echo "SOMETHING FAILED"; exit 1; fi
echo "ALL PASSED"
