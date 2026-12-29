# Checks of LONG_ARMS_SHORT.md, one command: sh run.sh   (a few minutes on 4 cores)
set -e
cd "$(dirname "$0")"
python3 check.py
g++ -O2 -std=c++17 -o piece piece.cpp
# the table found again from nothing (about 2 minutes): same number of starts, none uncovered
g++ -O2 -std=c++17 -o find find.cpp
./find 8 4 1,0,2,3
for a in "1 500 1" "1 500 2" "2 500 3" "3 120 4"; do python3 trees.py $a > out_$(echo $a | tr ' ' _).txt & done
for j in 1 2 3 4; do wait %$j; done
cat out_*.txt
rm -f piece find out_*.txt
