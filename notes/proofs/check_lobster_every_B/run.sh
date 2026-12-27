# The check of ../lobster_every_node_B_27dec.md.   sh run.sh [DIR for the binaries]      about 12 minutes on 4 cores
# LONG=1: the Cut lemma also on all side words of 12 letters (4 minutes more)
set -e; cd "$(dirname "$0")"; D=${1:-/tmp/lob_every_B}; mkdir -p $D; W=../check_lobster_every/lemmaW.txt; G="g++ -O3 -march=native -std=c++17 -pthread"
$G -o $D/cut cut.cpp & $G -o $D/thm thm.cpp & $G -o $D/stiff stiff.cpp & wait
python3 lemmaw.py $W
$D/cut exhaustive 11                                  # the Cut lemma: never more than two bad cuts
[ -z "$LONG" ] || $D/cut exhaustive 12
for s in 1 2; do $D/cut random 30000 $s > $D/cr$s & done
for s in 1 2; do $D/cut broken 30000 $s > $D/cb$s & done
$D/thm 1 110 2000 20000 1 0 > $D/t1 &                  # Theorem 1: conditions and pairs
$D/thm 1 110 420 300 2 1 > $D/t2 &                     # Theorem 1: whole labellings
$D/thm 2 4500 6500 4000 3 0 $W > $D/t3 &               # Theorem 2: conditions and pairs
$D/thm 2 4500 5500 40 4 1 $W > $D/t4 &                 # Theorem 2: whole labellings
wait
cat $D/cr1 $D/cr2 $D/cb1 $D/cb2 $D/t1 $D/t2 $D/t3 $D/t4   # each: 0 more than two; text failed 0
$D/stiff count; $D/stiff smallest; $D/stiff search | tail -n 1
