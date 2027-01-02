#!/bin/sh
# For notes/zero_few_nonleaves.md; one thread.  The searches are random: "not settled" means "not found".
cd "$(dirname "$0")"
python3 opening.py 9 | grep -v "not settled"
python3 linear.py 8 5
python3 ../../figs/zero_few_nonleaves.py
