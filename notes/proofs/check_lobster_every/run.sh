# The checks of ../lobster_every_node_27dec.md.   sh run.sh [DIR for the binaries]      about 70 s on 4 cores
set -e; cd "$(dirname "$0")"; D=${1:-/tmp/lob_every}; mkdir -p $D; G="g++ -O2 -march=native -std=c++17 -pthread -w"
$G -o $D/shift shift.cpp & $G -o $D/rule rule.cpp & $G -o $D/follow follow.cpp & wait
$D/shift 12 8 $D/lemmaW.txt | tail -1            # finds Lemma W again: 0 open
python3 checkW.py lemmaW.txt                     # second program, no search, on the committed list: 0 open
for s in 1 2 3; do $D/rule 1200000 $s > $D/rule$s & done
$D/follow spine 170 3000 20000 8 0 > $D/f1 &     # Theorem 1 as written, only the conditions
$D/follow spine 170 400 150 2 1 > $D/f2 &        # Theorem 1 with whole labellings built and tested
$D/follow all 5600 6500 250 12 0 > $D/f3 &       # Theorem 2 as written
$D/follow all 5600 6300 10 21 1 > $D/f4 &         # Theorem 2 with whole labellings
$D/follow spine 120 600 3000 5 0 40 50 > $D/f5 & wait # below the numbers of Theorem 1 (observation)
tail -n 2 $D/rule1 $D/rule2 $D/rule3        # section 2: wrong 0, all four bad 0
cat $D/f1 $D/f2 $D/f3 $D/f4 $D/f5                # each: failed 0
