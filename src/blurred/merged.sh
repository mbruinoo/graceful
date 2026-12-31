#!/bin/sh
# DEPTH_LOG.md section 6. About 2 minutes, 4 at a time.
cd "$(dirname "$0")"; export OPENBLAS_NUM_THREADS=1
printf '%s\n' 0,40,1,16,1 3,20,1,4,1 3,20,2,1,1 3,20,1,1,1 0,40,1,4,1 1,40,1,4,1 2,40,1,4,1 2,20,1,4,1 0,20,2,4,1 1,20,2,4,1 2,20,2,4,1 1,20,3,1,1 | xargs -P 4 -n 1 timeout 170 python3 merged.py > merged.tmp 2>&1; rc=$?
sort merged.tmp > merged.out; rm merged.tmp; echo "exit code $rc (0 = every numbering one-to-one)" >> merged.out
