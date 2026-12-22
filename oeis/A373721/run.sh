#!/bin/sh
# ./run.sh FROM TO [options of a373721]     all trees on FROM..TO nodes, in pieces, on JOBS processes (default: all cores)
# Results go to $OUT (default ./out): one file per piece, and one line per size in times.txt.  Finished pieces are not run again.
set -e
from=$1; to=$2; shift 2
OUT=${OUT:-out}; JOBS=${JOBS:-$(nproc)}; mkdir -p "$OUT"
[ -x "$OUT/a373721" ] || g++ -O3 -march=native -o "$OUT/a373721" a373721.cpp
export OUT OPT="$*"
for n in $(seq "$from" "$to"); do
  export n; mod=1; [ "$n" -ge 17 ] && mod=16; [ "$n" -ge 22 ] && mod=128; export mod
  t0=$(date +%s.%N)
  seq 0 $((mod - 1)) | xargs -P "$JOBS" -I{} sh -c '
    f=$OUT/r$n.{}; grep -q ^S $f 2>/dev/null && exit 0
    nauty-gentreeg -pq $n {}/$mod | $OUT/a373721 $n $OPT > $f.tmp && mv $f.tmp $f'
  t1=$(date +%s.%N)
  cat $(seq -f "$OUT/r$n.%g" 0 $((mod - 1))) | awk -v n="$n" -v m="$mod" -v t="$t0 $t1" -v o="$OPT" '
    /^S/ { k++; for (i = 3; i <= NF; i++) { split($i, a, "="); if (a[1] == "maxsteps") { if (a[2] > M) M = a[2] } else s[a[1]] += a[2] } }
    END  { if (k != m) exit 1; split(t, T, " ")
           printf "n=%d trees=%d kinds=%d nodes=%d searched=%d fail=%d failkinds=%d failnodes=%d no=%d maxsteps=%d seconds=%.1f %s\n",
                  n, s["trees"], s["kinds"], s["nodes"], s["searched"], s["fail"], s["failkinds"], s["failnodes"], s["no"], M, T[2] - T[1], o }' | tee -a "$OUT/times.txt"
done
