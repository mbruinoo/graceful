#!/bin/sh
# Fresh reader, Theorem M (notes/proofs/theoremM_fresh.md). About 6 minutes, one thread; starts_fresh.py needs networkx.
cd "$(dirname "$0")" || exit 1
python3 twostars_fresh.py
python3 blocks_fresh.py
python3 slots_fresh.py
python3 starts_fresh.py 4 1100000
