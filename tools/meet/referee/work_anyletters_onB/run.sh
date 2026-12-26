# Referee on reader B, Statement T.   sh run.sh DIR     about half a minute; needs no table and no scratch store
set -e; cd "$(dirname "$0")"; D=${1:-/tmp/anyletters_onB}; mkdir -p $D
for f in lemma far; do g++ -std=c++20 -O2 -march=native -o $D/$f $f.cpp; done
$D/lemma 28 > $D/lemma.txt & a=$!; $D/far 62 > $D/far.txt & b=$!; $D/far 46 3 > $D/far3.txt & c=$!
wait $a; wait $b; wait $c; cat $D/lemma.txt $D/far.txt $D/far3.txt
