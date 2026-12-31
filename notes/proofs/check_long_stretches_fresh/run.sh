#!/bin/sh
# rows and Lemma S, then whole trees; temporary files in $T (default: a new temporary directory)
cd "$(dirname "$0")"; export PYTHONDONTWRITEBYTECODE=1; T=${T:-$(mktemp -d)}; g++ -O2 -o $T/final final.cpp
python3 rows.py
go(){ rm -f $T/t.*; python3 tree.py $1 $2 $3 $4 $5 $T/t && [ -f $T/t.bin ] && $T/final $T/t; }
for s in $(seq 1 14); do go $s 4 $((3+s%3)) 32000 1.2; done
for s in $(seq 1 12); do go $s 5 $((4+s%5)) 56000 1.25; done
go 3 5 3 60000 2.5; go 4 5 3 60000 2.5
# damaged: two edges get their upper ends exchanged
[ -f $T/t.bin ] && python3 - $T/t.bin <<'P' && $T/final $T/t
import sys,numpy as np
a=np.fromfile(sys.argv[1],dtype=np.int64); a[[1001,2001]]=a[[2001,1001]]; a.tofile(sys.argv[1])
P
true
# own lead: pendant leaves at the branch nodes
python3 lead_patch.py
gl(){ rm -f $T/t.*; python3 lead_patch.py $1 $2 $3 $4 $5 $T/t && [ -f $T/t.bin ] && $T/final $T/t; }
for s in $(seq 21 32); do gl $s 4 $((3+s%3)) 32000 1.2; done
for s in 21 22 23; do gl $s 5 $((5+s%3)) 56000 1.2; done
true
