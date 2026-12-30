#!/bin/sh
# run.sh outdir first last mods... : one file per n, stops at the first n that exceeds PERN seconds
out=$1; a=$2; b=$3; shift 3
for n in $(seq $a $b); do s=$(date +%s); timeout ${PERN:-900} ./cordial_exc $n "$@" > $out/n$n.txt || { echo "n=$n TIMEOUT"; break; }
  echo "$(tail -1 $out/n$n.txt)  $(( $(date +%s)-s ))s"; done
