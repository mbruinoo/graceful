#!/bin/bash
# scan two (or more) fat groups over a reserved block, steps 1,2; print non-UNSAT
L=$1; shift
for res in 0 1 2 3 4 5 6 7 8; do
 for k1 in 3 5 7 9; do for k2 in 3 5 7 9 11; do
  [ $k2 -lt $k1 ] && continue
  for extra in "" "1" "1 1"; do
   timeout 60 python3 apfat.py $L $k1 $k2 $extra --res $res --time 8 2>&1 | head -1 | grep -v UNSAT
  done
 done; done
done
