#!/bin/sh
# twoleg.py for single L values 23..40, at most 600 s each (TIMEOUT = undecided)
for L in $(seq 23 40); do
  r=$(timeout 600 python3 -c "import sys; sys.dont_write_bytecode=True; from twoleg import find; r=find($L); print($L, r if r else 'NONE')")
  [ -z "$r" ] && r="$L TIMEOUT"
  echo "$r"
done
