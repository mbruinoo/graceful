#!/bin/sh
# Reproduces tools/meet/referee/gluing_A.md. One thread, one step at a time, each step under 9 minutes; about 50 minutes in all.
# Logs and the binary go to a temporary directory (first argument, default mktemp).
cd "$(dirname "$0")" || exit 1
W=${1:-$(mktemp -d)}; mkdir -p "$W"; Z=$W/z
g++ -O3 -march=native -o "$Z" z.cpp || exit 1
export PYTHONDONTWRITEBYTECODE=1
timeout 530 python3 small.py "$Z" 14 > "$W/small.txt"              # all pairs to 14 nodes, exact, ratios
timeout 530 python3 exhaust.py "$Z" 15 "$W/parts.pkl" 500 > "$W/ex15.txt"
timeout 530 python3 big.py "$Z" fam20 480 > "$W/fam.txt"           # families near the exceptions, to 20 nodes
timeout 530 python3 big.py "$Z" 14-18 300 > "$W/r1.txt"            # random pairs
timeout 530 python3 big.py "$Z" 19-24 240 > "$W/r2.txt"
timeout 530 python3 noalpha.py "$Z" all 420 > "$W/na.txt"          # neither part has an alpha-labelling at the root
timeout 530 python3 noalpha.py "$Z" 17 300 > "$W/nar.txt"
cat "$W/fam.txt" "$W/r1.txt" "$W/r2.txt" "$W/na.txt" "$W/nar.txt" > "$W/und.txt"
timeout 530 python3 retry.py "$Z" "$W/und.txt" 480 200000000 > "$W/retry.txt"
timeout 530 python3 side.py "$Z" > "$W/side.txt"                   # ratio 1 on D(a,b); hanging a leg
grep -h "FAILURE" "$W"/*.txt || echo "no failure"; tail -n 1 "$W"/*.txt; echo "logs in $W"
