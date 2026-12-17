#!/bin/bash
# usage: runfam.sh FAMILY...   -- fast L+D search (HEUR 4, 1 s cap, W=1000) on fam_FAMILY.txt;
# writes fam/FAMILY.sum (count per status) and fam/FAMILY.left (lines not built).
H=$(dirname $0)
for f in "$@"; do
  $H/ldsearch 1 1000 4 < $H/fam_$f.txt | awk -v L=$H/fam/$f.left '{c[$5]++; if ($5!="status=built") print > L} END {for (s in c) print c[s], s}' > $H/fam/$f.sum
  touch $H/fam/$f.left
done
