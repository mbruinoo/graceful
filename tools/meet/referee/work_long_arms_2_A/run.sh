# Referee A's checks of LONG_ARMS_2.md, one command: sh run.sh   (about 15 minutes on 4 cores, without the short search)
set -e
cd "$(dirname "$0")"
g++ -O2 -std=c++17 -o piece piece.cpp
python3 smallU.py
python3 t1.py 1
for s in 1 2 3 4; do python3 t2.py $s 500 > t2_$s.txt & done; wait; tail -qn1 t2_?.txt
for s in 1 2 3 4; do python3 t3.py $s 80 > t3_$s.txt & done; wait; tail -qn1 t3_?.txt
# complete search, three stretches at one node, per total size n (n <= 18 takes some minutes)
g++ -O2 -std=c++17 -o short short.cpp
for n in $(seq 4 18); do ./short 24 $n; done
