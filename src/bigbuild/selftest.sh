#!/bin/bash
# selftest.sh: consistency checks of bigbuild's move generators and of NONE answers.
#  1. the direct near-miss generator equals the generic two-leaf generator filtered to N moves (every state the
#     DFS visits on 10 random 40-dot trees, 5 s each);
#  2. every step of found chains is found again by the backward (peel) generator (20-dot trees, classes T, N, A);
#  3. NONE answers agree with src/pairrule/bigsearch (exhaustive over every start edge) on 20-dot spiders and
#     random trees, class T; and the pairrule counterexample S(4,4,6) needs two N moves (maxtwo=1: NONE).
cd "$(dirname "$0")"; S=$(mktemp -d)
python3 gen.py random 40 10 6 > $S/r40.txt
echo "1. direct N generator against the generic one:"
CHECKN=1 ./bigbuild N --cap 5 < $S/r40.txt 2>&1 >/dev/null | grep "CHECKN" | awk '{s=$2; b+=0} /mismatch/{bad++} /states/{last=$0} END{print "   " last}'
echo "2. backward generator re-finds every forward step:"
(python3 gen.py random 20 5 1; python3 gen.py spider 20 5 1) > $S/t20.txt
for C in T N A; do SELFTEST=1 ./bigbuild $C --cap 2 < $S/t20.txt 2>&1 >/dev/null | awk -v c=$C '{m+=$3; t++} END{printf "   class %s: %d chains, %d steps missed\n", c, t, m}'; done
echo "3. NONE against pairrule/bigsearch (class T, every start edge):"
(cd ../pairrule && g++ -O2 -o $S/bigsearch bigsearch.cpp)
(python3 gen.py spider 20 10 2; python3 gen.py random 20 10 2) > $S/x.txt
paste -d' ' <(./bigbuild T --exhaust --cap 120 < $S/x.txt | awk '{print $6}') <($S/bigsearch T 100000000 -1 < $S/x.txt | awk '{print ($4 ? "FOUND" : "NONE")}') | sort | uniq -c | sed 's/^/   /'
echo "   S(4,4,6), maxtwo=1 / maxtwo=2:"
for r in maxtwo=1 maxtwo=2; do echo "0-1 1-2 2-3 3-4 4-5 1-6 6-7 7-8 8-9 0-10 10-11 11-12 12-13 13-14" | ./bigbuild N --exhaust --rule $r | awk -v r=$r '{print "   " r, $6}'; done
rm -rf $S
