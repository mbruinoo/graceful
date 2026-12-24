#!/bin/bash
# joins + search for the words with a pair without a usable cut, 42..64 nodes; needs the lists out/s<n>.txt of sweep
while pgrep -f "jn41.txt" >/dev/null; do sleep 2; done
DUMP=/tmp/tabs OMP_NUM_THREADS=2 out/jn 17 32 59 16 8000 out/jn59.txt 42 out/s%d.txt > out/jn59.log 2>&1
while [ ! -f out/sweeps.done ]; do sleep 2; done
DUMP=/tmp/tabs OMP_NUM_THREADS=4 out/jn 17 32 64 16 8000 out/jn64.txt 60 out/s%d.txt > out/jn64.log 2>&1
