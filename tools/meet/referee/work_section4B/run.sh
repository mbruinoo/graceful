#!/bin/sh
# usage: sh run.sh   (builds and runs; at most 4 processes)
cd "$(dirname "$0")"; B=$(mktemp -d); g++ -O2 -o $B/g4 gadget4.cpp || exit 1
{
for m in sums diff; do for fam in path spider subbin subrand comb giant; do
  for g in 2 3; do echo "$fam $m 1 1 none $g"; done
done; done
for m in sums diff; do for g in 4 5 "2 2" 8 "4 2" "2 2 2" 9 "3 3"; do echo "subrand $m 0.2 2 none $g"; echo "subbin $m 0.1 3 skew $g"; done; done
for g in 16 "2 2 2 2" 27 "6 5"; do echo "subrand sums 0.03 4 none $g"; echo "comb diff 0.03 5 none $g"; done
} > $B/jobs
xargs -P2 -I{} sh -c "o=\$(timeout 150 $B/g4 {}); echo \"{}: \$o (exit \$?)\"" < $B/jobs
echo CONTROLS
for c in "noleafcond sums 3" "noleafcond diff 8" "nophi sums 5" "nophi diff 9" "noparity diff 5" "noparity sums 2 2 2" "nohall diff 5" "nohall sums 9" "nominus diff 5" "nominus diff 9" "nolast diff 4" "nolast sums 2 2" "nolast diff 8"; do
  set -- $c; n=$1; m=$2; shift 2; f=0; for sd in 1 2 3 4 5 6 7 8; do timeout 150 $B/g4 subrand $m 0.05 $sd $n $@ | grep -q '^FAIL' && f=$((f+1)); done; echo "control $n $m $@: failed $f of 8"; done
rm -r $B
