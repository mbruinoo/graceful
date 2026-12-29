# Checks of LONG_ARMS_4.md, one command: sh src/lobster/longarms4/run.sh   (a few minutes on 4 cores)
set -e
cd "$(dirname "$0")"
g++ -O2 -std=c++17 -o point point.cpp
for s in 2 3 4 5; do ./point 6 60 $s > out$s.txt 2>&1 & done; wait
cat out?.txt
rm -f point out?.txt
