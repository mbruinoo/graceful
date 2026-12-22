#!/bin/bash
# flags every tried root without a build (0 or ?); a tree with no root tried (the path, ROOTS=3) counts as fine
# deep.sh N M K... : slices K of M of all trees on N nodes, one process per slice; counts only, bad lines kept in $OUT.bad
n=$1; m=$2; shift 2; for k in "$@"; do ./gen $n $k $m | ./closed | awk -v n=$n -v k=$k -v f=${OUT:-deep}.$n.$k.bad 'BEGIN{printf "" > f} {c++; if(/:[0?]/) {b++; print >> f}} END{print n, "slice", k, "trees", c, "with a tried root not shown", b+0}' & done; wait
