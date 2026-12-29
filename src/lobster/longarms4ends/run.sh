# Checks of LONG_ARMS_4_ENDS.md, one command: sh src/lobster/longarms4ends/run.sh   (under 30 minutes on 4 cores)
cd "$(dirname "$0")" || exit 1
g++ -O2 -std=c++17 -o piece piece.cpp || exit 1
for s in 11 12 13 14; do python3 ends.py $s 400 7000 > out$s.txt & done; wait
for s in 21 22 23 24; do python3 ends.py $s 60 40000 comb > out$s.txt & done; wait
cat out??.txt
