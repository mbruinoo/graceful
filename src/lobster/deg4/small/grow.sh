#!/bin/sh
# Grow to closure: walk, give every refused word a chain, repeat.   sh grow.sh WORKDIR CHOSEN [ROUNDS]
# WORKDIR holds rows.txt (the big table) and the programs grow and collect.
cd "$1"; T=$2; i=0
while [ $i -lt ${3:-60} ]; do
  i=$((i+1)); : > ref.txt
  REFUSED=ref.txt CAP=${CAP:-20000} timeout 1200 ./collect $T walk edabc012 > walk.log 2>/dev/null
  n=$(wc -l < ref.txt)
  echo "round $i: $(wc -l < $T) rows, $n refused; $(tail -1 walk.log)"
  [ $n -eq 0 ] && break
  ./grow rows.txt $T -w ref.txt $GOPT 2>/dev/null
done
