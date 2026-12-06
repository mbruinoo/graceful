#!/bin/bash
cd /home/user/graceful/src/attack2/referee_stems_R
run(){ timeout 150 python3 -B coreenum.py "$@" 2>&1 | tail -1 || true; [ ${PIPESTATUS[0]} -eq 124 ] && echo "TIMEOUT $@"; }
for J in 2 3 4 5; do run $J 1 1 0; done
for J in 2 3 4 5; do run $J 2 1 0; done
for J in 2 3 4 5 6; do run $J 3 1; done
for J in 2 3 4 5; do run $J 3 2; done
for J in 2 3 4 5 6; do run $J 4 1; done
for J in 2 3 4 5; do run $J 4 2; done
for J in 2 3 4 5; do run $J 5 1; done
for J in 2 3 4; do run $J 6 1; done
for J in 2 3; do run $J 6 2; done
for J in 3 4; do run $J 12 1; done
