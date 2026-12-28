#!/bin/sh
# Everything PAIRS.md quotes: sh src/lobster/pairs/run.sh   (4 cores, about 30 minutes; tables in $PAIRS_CACHE)
cd "$(dirname "$0")" || exit 1
export PAIRS_CACHE="${PAIRS_CACHE:-/tmp/pairs}"
g++ -O2 -std=c++17 -pthread -o met met.cpp && g++ -O2 -std=c++17 -pthread -o gmet gmet.cpp || exit 1
python3 scan.py 13                 # alpha, every word of 1..3 spine nodes to 13 nodes
python3 anal.py 13                 # weaker forms: shifted places; does the larger have an alpha-labelling at all
python3 one.py 22 6                # one spine node: alpha exactly when at most two branches are not bare
python3 howmany.py 18 2            # two and three spine nodes: how many non-bare branches
python3 howmany.py 18 3
python3 gscan.py 11                # graceful requests
python3 zero.py 11                 # only requests with a spine end on 0
python3 gcopies.py                 # graceful, three copies already there
python3 gfam.py
python3 bare.py 17                 # two bare leaves, by the number already there
python3 grow.py; CS=11,13,15 MAXN=36 python3 grow.py
python3 ggrow.py; CS=9,11 MAXN=29 python3 ggrow.py
LIM=45 python3 fam.py 11 $(seq 3 33)
python3 afam.py
python3 bfam.py
python3 thresh.py
