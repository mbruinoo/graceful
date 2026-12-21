#!/bin/bash
# death.sh SIZE FAMILY "INDICES" SEARCHCAP NODECAP CLASS : for the given benchmark trees, run a short search, then walk back
# along the deepest failed unpinned dive deciding each line exhaustively (NODECAP nodes each), and decide every child of the
# first live ancestor (which moves kill).  Output: out/death_SIZE_FAMILY_CLASS.txt
cd "$(dirname "$0")"; S=$1; K=$2; IDX=$3; CAP=$4; NC=$5; CLS=${6:-N}
for i in $IDX; do sed -n "$((i+1))p" ../bigbuild/bench/${S}_$K.txt | sed "s/^/$i /"; done |
  xargs -P 4 -L 1 sh -c 'I=$0; echo "$@" | CHILDREN=1 ./egd '"$CLS"' --cap '"$CAP"' --death '"$NC"' --tag '"$S"'_'"$K"'_${I}_' > out/death_${S}_${K}_${CLS}.txt
grep -c "^death" out/death_${S}_${K}_${CLS}.txt
