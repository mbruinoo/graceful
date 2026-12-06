#!/bin/bash
# scanfam.sh "T1 T2 .." LMAX : list L <= LMAX (m < 250) for which S(L,T) has no valid deal (spiderzig FREE=1)
T="$1"; LMAX=$2; t=0; for x in $T; do t=$((t+x)); done
out=""; for L in $(seq 2 $LMAX); do [ $((L+t)) -ge 250 ] && break; r=$(ZLIMIT=200000000 FREE=1 /tmp/claude-0/spiderzig 0 $L $T | head -1); [ "$r" != "found" ] && out="$out $L($r)"; done
echo "T=($T) L<=$LMAX no deal:$out"
