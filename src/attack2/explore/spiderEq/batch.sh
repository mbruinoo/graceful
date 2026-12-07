#!/bin/bash
# usage: batch.sh OUT "L w1 w2 .. p" ...
out=$1; shift
for spec in "$@"; do
  set -- $spec; L=$1; shift; n=$#; p=${!n}; ws="${@:1:$((n-1))}"
  name=L${L}_$(echo $ws | tr ' ' '_')_$p
  timeout 700 python3 fatk.py $L $ws --thin $p --time ${TL:-300} > /tmp/claude-0/-home-user-graceful/0371e752-f73a-552a-b40d-e3821e32333f/scratchpad/o_$name.txt 2>&1
  head -1 /tmp/claude-0/-home-user-graceful/0371e752-f73a-552a-b40d-e3821e32333f/scratchpad/o_$name.txt >> $out
  if grep -q SHAPE /tmp/claude-0/-home-user-graceful/0371e752-f73a-552a-b40d-e3821e32333f/scratchpad/o_$name.txt; then
    grep SHAPE /tmp/claude-0/-home-user-graceful/0371e752-f73a-552a-b40d-e3821e32333f/scratchpad/o_$name.txt | sed 's/^SHAPE //' > shapes/$name.json
    python3 shape.py shapes/$name.json ${DMIN:--20} 80 | head -1 | cut -c1-150 >> $out
  fi
done
