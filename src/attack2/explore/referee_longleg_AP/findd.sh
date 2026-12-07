#!/bin/bash
# smallest target dmax such that no play covers depth target+1 (monotone); uses ./win
m=$1; shift
lo=0
t=$lo
while true; do
  r=$(./win $m $t "$@")
  if echo "$r" | grep -q "does not exist"; then echo "m=$m legs=$* 0 : d_max=$t  ($r)"; break; fi
  t=$((t+1))
  if [ $t -gt 118 ]; then echo "m=$m legs=$* : >118"; break; fi
done
