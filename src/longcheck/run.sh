#!/bin/sh
# Rebuilds the table of notes/long_constants.md, then rechecks at larger n. Seconds.
cd "$(dirname "$0")" && python3 table.py 550000 && python3 certify.py &&
for n in 545458 600000 10000000 1000000000; do echo "n=1e$n:"; python3 table.py $n | grep '^rows'; done
