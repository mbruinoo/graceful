# Checks of LONG_ARMS.md, one command: sh src/lobster/longarms/run.sh   (about 1 minute on 4 cores)
set -e
cd "$(dirname "$0")"
python3 utest.py
g++ -O2 -std=c++17 -o build build.cpp
for s in "1 0" "2 0" "3 1" "4 1"; do set -- $s; ./build 1000 5000 60 $1 $2 > out$1.txt 2>&1 & done; wait
grep -h "trees right" out?.txt
rm -f build out?.txt
