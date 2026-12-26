#!/bin/bash
# The 64-sum mask in ../wide.h, before and after. Usage: run.sh DIR ; DIR holds big.bad (scratch store, wide/reader_B_unsettled_demands_14_30.txt.gz) and gets everything else.
set -e; D=$1; H=$(cd "$(dirname "$0")" && pwd); F="-O3 -march=native -std=c++17 -fopenmp"
for v in before after; do mkdir -p $D/$v; cp $H/../{base,dem,sweep,places}.cpp $H/forced.cpp $D/$v/; done
cp $H/../wide.h $D/before/; cp $H/wide.h $D/after/
for v in before after; do for p in forced base dem sweep places; do g++ $F -o $D/$v/$p.x $D/$v/$p.cpp; done; echo "== $v"; $D/$v/forced.x; done
