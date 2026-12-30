#!/bin/sh
# Reader B's checks for notes/proofs/smaller_B_30dec.md.  About 5 minutes on 4 cores,
# 4 processes, under 4 GB each.  Needs g++ and python3 (standard library only).
cd "$(dirname "$0")" || exit 1
tmp=$(mktemp -d); trap 'rm -rf "$tmp"' EXIT
g++ -O2 -o "$tmp/whole" whole.cpp || exit 1
ok=1
"$tmp/whole" hall || ok=0
python3 lemmas.py || ok=0
python3 constants.py || ok=0

FAMS="A1 A2 A3 A4 A5 A6 B1 B2 B3 B4 B5"
# 1. whole trees at the theorem's own size (inner nodes = ceil(W0 k))
: > "$tmp/jobs"
for f in $FAMS; do
  for k in 2 3 4 5; do echo "$k sum $f 1 1"; echo "$k diff $f 1 2"; done
  for g in 2,2 2,3; do echo "$g sum $f 1 3"; done
done >> "$tmp/jobs"
for f in A2 A4 B1 B4; do
  for g in 8 2,4 2,2,2 3,3; do echo "$g sum $f 1 4"; done; echo "8 diff $f 1 5"
done >> "$tmp/jobs"
# 2. larger groups at 1/100 of that size (A4, the fewest bearers case A allows,
#    at 1/5: at 1/100 it has too few leaves of one pattern)
for k in 6 7 8 9 16; do echo "$k diff A4 0.2 7"; done >> "$tmp/jobs"
for f in A1 A2 A3 A5 A6 B1 B2 B3 B4 B5; do
  for g in 6 7 11 16 2,6 4,4 2,2,2,2 5,5 3,9; do echo "$g sum $f 0.01 6"; done
  for k in 6 7 8 9 16; do echo "$k diff $f 0.01 7"; done
done >> "$tmp/jobs"
for g in 6 7 11 16 2,6 4,4 2,2,2,2 5,5 3,9; do echo "$g sum A4 0.2 6"; done >> "$tmp/jobs"
xargs -P 4 -n 5 sh -c '"$0" "$1" "$2" "$3" "$4" "$5" || true' "$tmp/whole" < "$tmp/jobs" > "$tmp/out"
total=$(wc -l < "$tmp/jobs"); good=$(grep -c '^OK' "$tmp/out")
echo "whole trees: $good of $total right ($(grep '^OK' "$tmp/out" | grep -c ' x1 ') of them at the theorem's size)"
grep -v '^OK' "$tmp/out"
awk '/^OK/ { for (i=1;i<=NF;i++) { if ($i ~ /^n=/) { v=substr($i,3)+0; if (v>n) n=v } if ($i ~ /^dev/) { split($i,a,"="); if (a[2]>d) d=a[2] } } }
     END { printf "largest tree %d nodes; wanted counts off by at most %.2f of what is allowed\n", n, d }' "$tmp/out"
[ "$good" = "$total" ] || ok=0

# 3. controls: each removes one ingredient.  It fails only where the ingredient is
#    needed (trade and parity cycle: for about half of the random numberings)
ctl() {  # name, list of instances
  name=$1; shift; bad=0; all=0
  for inst in "$@"; do for seed in 1 2 3 4 5 6; do
    all=$((all+1)); "$tmp/whole" $inst 0.01 $seed $name >/dev/null || bad=$((bad+1))
  done; done
  echo "control $name: $bad of $all fail"
  [ $((3*bad)) -ge $all ] || ok=0
}
ctl noC1     "3 diff A5" "4 diff B1" "2,2 sum B4"
ctl noC2     "3 sum A2" "3 diff A5" "4 diff B1" "2,2 sum B4"
ctl nohall   "3 sum A2" "4 diff B1" "2,2 sum B4"
ctl notrade  "2,2 sum B4" "2,2,2 sum B4"
ctl noparity "2,3 sum B4" "2,3 sum B2"

[ $ok = 1 ] && echo "ALL PASSED" || { echo "SOMETHING FAILED"; exit 1; }
