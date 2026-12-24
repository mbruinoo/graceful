#!/bin/bash
# after jn41 and the lists: joins + search for the listed pairs of 42..64 nodes (no use of Lemma 1 beyond the lists)
while pgrep -f "jn41.txt" >/dev/null; do sleep 2; done
DUMP=/tmp/tabs OMP_NUM_THREADS=2 out/jn 17 32 54 16 8000 out/jn54.txt 42 out/s%d.txt > out/jn54.log 2>&1
while pgrep -x sweep >/dev/null; do sleep 2; done
DUMP=/tmp/tabs OMP_NUM_THREADS=4 out/jn 17 32 64 16 8000 out/jn64.txt 55 out/s%d.txt > out/jn64.log 2>&1
