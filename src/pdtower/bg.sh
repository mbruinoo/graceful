#!/bin/bash
# bg.sh: the longer runs, one after the other: S for deg v >= 3 at 16 (rest) and 17 nodes, rules at 15
grep -vxFf <(awk '{print $1}' out/v16.r) out/v16 > out/v16b; THREADS=3 out/up 2 5 40 < out/v16b > out/v16b.r
out/trees 17 r | awk '{print $NF}' | python3 -c "
import sys
from nogr import deg
for l in sys.stdin:
    if deg(l.strip())>=3: print(l.strip())" > out/v17
THREADS=3 out/up 2 5 40 < out/v17 > out/v17.r
out/rule 15 > out/rule15.log
