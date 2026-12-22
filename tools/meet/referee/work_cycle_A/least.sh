#!/bin/sh
# least longest cycle of a spider with v at the centre.  usage: least.sh binary secs leg1 leg2 ...
B=$1; S=$2; shift 2; n=1; for l in "$@"; do n=$((n+l)); done
for k in 1 2 3 4 5 6 7; do r=$($B $k $S 0 "$@"); case "$r" in *YES*) echo "n=$n legs $*: $k"; exit;; *TIMEOUT*) echo "n=$n legs $*: $k or more (clock)"; exit;; esac; done
