#!/bin/bash
# ./check.sh STAGE FROM TO     side checks against the results of run.sh in $OUT (default ./out); prints one line per size
#   complete  every node of every tree by complete() alone, no quick search
#   branches  the same with equal branches NOT skipped                      failing-branches: only the trees on the list
#   fast      with the -fast shortcuts (one node per kind; n-1-label)
#   every2    method 2 (second.cpp) on every node of every tree
#   fail2     method 2 on every failing node
#   sat       method 3 (satcheck.py) on every failing node                  plainsat: with no ordering of equal leaves
# "same" = exactly the same failing nodes in exactly the same trees as the main run.
set -e -o pipefail
stage=$1; OUT=${OUT:-out}; JOBS=${JOBS:-$(nproc)}; P=$OUT/a373721
tmp=$(mktemp -d); trap 'rm -rf $tmp' EXIT
[ -x $OUT/second ] || { g++ -O3 -march=native -o $tmp/second second.cpp && mv $tmp/second $OUT/second; }
export OUT tmp
pairs() { awk -F'|' '/^F/ { n = split($2, r, " "); for (i = 1; i <= n; i++) print "F", r[i] $3 }' "$@"; }   # F root p1 ... pn
for n in $(seq $2 $3); do
  export n; cat $OUT/r$n.* > $tmp/main; pairs $tmp/main | sort > $tmp/want; t0=$SECONDS
  mod=1; [ $n -ge 13 ] && mod=16; export mod
  all() { seq 0 $((mod-1)) | OPT="$*" xargs -P $JOBS -I{} sh -c 'nauty-gentreeg -pq $n {}/$mod | $OUT/a373721 $n $OPT > $tmp/p.{}'; cat $tmp/p.*; }
  case $stage in
    complete) all -onlycomplete | pairs | sort > $tmp/got ;;
    branches) all -onlycomplete -allbranches | pairs | sort > $tmp/got ;;
    failing-branches) awk -F'|' '/^F/{print $3}' $tmp/main | $P $n -onlycomplete -allbranches | pairs | sort > $tmp/got ;;
    fast) all -fast | pairs | sort > $tmp/got ;;
    every2) seq 0 $((mod-1)) | xargs -P $JOBS -I{} sh -c 'nauty-gentreeg -pq $n {}/$mod | awk "{for (i = 1; i <= NF; i++) print \"F\", i, \$0}" | $OUT/second > $tmp/p.{}'
            cat $tmp/p.* | tee >(wc -l > $tmp/count) | sed -n 's/^NO [0-9]* //p' | sort > $tmp/got ;;
    fail2) $OUT/second < $tmp/want > $tmp/ans; sed -n 's/^NO [0-9]* //p' $tmp/ans | sort > $tmp/got ;;
    sat|plainsat) [ $stage = plainsat ] && export PLAIN=1
         r=$(python3 satcheck.py $JOBS < $tmp/want); [ "$r" = "n=$n UNSAT $(wc -l < $tmp/want)" ] && cp $tmp/want $tmp/got || { echo "n=$n $r"; exit 1; } ;;
    *) echo "unknown stage"; exit 1 ;;
  esac
  cmp -s $tmp/got $tmp/want || { echo "$stage n=$n DIFFERENT"; exit 1; }
  echo "$stage n=$n same ($(wc -l < $tmp/got) failing nodes) $((SECONDS-t0)) s"
done
