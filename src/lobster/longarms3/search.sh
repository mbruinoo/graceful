# The random-shape tally of LONG_ARMS_3.md section 3 (about 10 minutes on 4 cores). Columns: shape J seed spread.
set -e
cd "$(dirname "$0")"
g++ -O3 -march=native -std=c++17 -o rough rough.cpp
(for J in 3 5 7 9; do for s in 11 12 13 14 15 16; do echo "rand $J $s 0"; done; done
 for J in 3 5 7; do for s in 21 22 23 24 25 26; do echo "rand $J $s 1"; done; done) | xargs -P4 -n4 sh -c 'timeout 150 ./rough $0 $1 3 3 1000 6000000 $2 $3 > o_$0_$1_$2.txt || true'
for f in o_*.txt; do echo "$f $(grep -c FOUND $f) $(grep -c EXACT $f)"; done
rm -f rough o_*.txt
