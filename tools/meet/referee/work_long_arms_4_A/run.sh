# Referee A's runs: sh run.sh   (under 30 minutes on 4 cores)
cd "$(dirname "$0")"
g++ -O2 -std=c++17 -o piece piece.cpp || exit 1
for s in 11 12 13; do python3 build.py $s 400 6000 > out_$s.txt & done; python3 build.py 14 60 60000 > out_14.txt & wait
for s in 21 22 23 24; do python3 build.py $s 60 40000 comb > out_$s.txt & done; wait
cat out_*.txt
