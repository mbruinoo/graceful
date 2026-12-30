#!/bin/sh
# Reader B's check of "every tree is 6-gracious and 7-gracious".  sh notes/proofs/check_gracious6_B/run.sh   (about 1.5 minutes, 4 threads)
# Needs g++ and python3, nothing else.  Prints "ALL PASSED" only if every check passed and every control failed as it should.
cd "$(dirname "$0")" || exit 2
D=$(mktemp -d); export PYTHONDONTWRITEBYTECODE=1
C=../../../src/gracious
g++ -O3 -o "$D/avoid" avoid.cpp || exit 2
no() { echo "FAILED: $1"; touch "$D/failed"; }
echo "--- half (A): every labelling, from the definition"
for k in 6 7; do python3 cert.py $k short_k$k.jsonl || no "short list $k"; done
for k in 2 3 4 5 6 7; do python3 cert.py $k $C/cert_k$k.jsonl.gz || no "certificate $k"; done
for k in 6 7; do python3 controls.py A $k short_k$k.jsonl || no "controls A $k"; done
echo "--- half (B): the written proof, step by step, short lists only"
python3 steps.py short_k6.jsonl > "$D/a1" || no "steps 6" &
python3 steps7.py short_k7.jsonl > "$D/a2" || no "steps 7" &
python3 small.py 6 short_k6.jsonl 10 > "$D/a3" || no "small 6" &
python3 small.py 7 short_k7.jsonl 12 > "$D/a4" || no "small 7" &
wait; cat "$D/a1" "$D/a2"; grep edges: "$D/a3" "$D/a4" | sed 's/^.*a3:/k=6 /; s/^.*a4:/k=7 /'
echo "--- half (B) again, by the closure (all rooted trees without a piece); short lists, then the authors' lists"
settle() { python3 prep.py $1 $2 "$D/t"; "$D/avoid" "$D/t" 2>/dev/null > "$D/o"; echo "k=$1 $2"; sed 1d "$D/o"; grep -q "^largest: $3 edges" "$D/o" || no "closure $1 $2"; }
settle 6 short_k6.jsonl 10; settle 7 short_k7.jsonl 12
settle 2 $C/cert_k2.jsonl.gz 1; settle 3 $C/cert_k3.jsonl.gz 4; settle 4 $C/cert_k4.jsonl.gz 9; settle 5 $C/cert_k5.jsonl.gz 8
settle 6 $C/cert_k6.jsonl.gz 10; settle 7 $C/cert_k7.jsonl.gz 12
echo "--- the induction run on trees; the closure against plain search; controls"
# every tree to 12 edges, trees that need repairs, random trees; then the closure against plain search and the controls: 4 at a time
for k in 6 7; do
  python3 putback.py $k short_k$k.jsonl small 12 > "$D/p1$k" 2>&1 || no "putback small $k" &
  python3 putback.py $k short_k$k.jsonl stars 3 20 > "$D/p2$k" 2>&1 || no "putback stars $k" &
done; wait
for k in 6 7; do
  python3 putback.py $k short_k$k.jsonl random 1 15 > "$D/p3$k" 2>&1 || no "putback random $k" &
  python3 compare.py $k $C/cert_k$k.jsonl.gz "$D/avoid" 1 25 > "$D/p4$k" 2>&1 || no "compare $k" &
done; wait
for k in 6 7; do
  python3 compare.py $k short_k$k.jsonl "$D/avoid" 2 40 control > "$D/p5$k" 2>&1 || no "compare control $k" &
done
for i in 1 2; do python3 controls.py B 6 short_k6.jsonl "$D/avoid" $i 2 > "$D/q6$i" 2>&1 || no "controls B 6" & done; wait
for i in 1 2 3 4; do python3 controls.py B 7 short_k7.jsonl "$D/avoid" $i 4 > "$D/q7$i" 2>&1 || no "controls B 7" & done; wait
cat "$D"/p?? "$D"/q??
if [ -e "$D/failed" ]; then echo "SOMETHING FAILED"; exit 1; fi
echo "ALL PASSED"
