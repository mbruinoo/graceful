#!/bin/sh
# least.sh BIN seconds legs...  : least k with a line, exact (NONE below it is exhaustive) or flagged
B=$1; S=$2; shift 2; k=1; f=""
while :; do o=$($B $k 1 $S 1 "$@" | tail -1); case "$o" in *FOUND*) echo "$* : $k $f"; exit;; *TIMEOUT*) f="$f ?$k";; esac; k=$((k+1)); [ $k -gt 30 ] && { echo "$* : >30 $f"; exit; }; done
