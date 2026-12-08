#!/bin/sh
# par.sh MOVES CAP IN OUT [SEEDFILE] : run lfmu (env MAXMU, MUEND passed through) split 4 ways
MV=$1; CAP=$2; IN=$3; OUT=$4; SEED=$5
D=$(mktemp -d); split -n l/4 -d "$IN" "$D/p"
for f in "$D"/p0*; do ./lfmu2 "$MV" "$CAP" $SEED < "$f" > "$f.out" & done; wait
cat "$D"/p0?.out > "$OUT"; rm -rf "$D"
