#!/bin/bash
# cploop.sh FILE ROUNDS SEC [B]: looks for a line serving CP(B) (default 5) for every tree in FILE: ROUNDS rounds of ../pdfind/beam with new seeds, SEC seconds a tree at most.  What is left is in FILE.left (open, not refuted)
f=$1; c=$((${4:-5})); cp $f $f.left; : > $f.ok
for r in $(seq 1 $2); do ../pdfind/beam $3 $((100+r)) < $f.left | grep FOUND | out/cpb | awk -v c=$c '$c==1{print $1}' >> $f.ok
 awk 'NR==FNR{d[$1]=1;next} !($1 in d)' $f.ok $f > $f.left; [ $((r%${EV:-10})) = 0 ] && echo "round $r left $(wc -l < $f.left)"; [ -s $f.left ] || break; done
echo "of $(wc -l < $f) left $(wc -l < $f.left)"
