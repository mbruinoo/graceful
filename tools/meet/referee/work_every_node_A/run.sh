# Referee A, row 345.  sh run.sh DIR   (DIR: where binaries go; 4 cores; about 50 minutes)
set -e; cd "$(dirname "$0")"; D=${1:-/tmp/every_node_A}; mkdir -p $D
for f in rules cut lemwmain thm1 thm2; do g++ -O3 -march=native -o $D/$f $f.cpp; done
$D/rules 11                                              # Rules 1-3 against the count, all pieces to 11 letters
for e in 10 11 12 13; do $D/cut all $e 5 5 6 0 1; done   # Cut lemma, all side words
for e in 14 15; do for p in 0 1 2 3; do $D/cut all $e 5 5 6 $p 4 & done; wait; done
# long near-regular sides: length, changed letters, tries, seed, letters left out, shortest M, shortest Y
$D/cut reg 20 1 1000000000 1 3 5 5 & $D/cut reg 26 1 1000000000 2 3 7 7 &
$D/cut reg 24 2 1000000000 3 5 5 5 & $D/cut reg 40 2 1000000000 4 23 7 7 & wait
$D/lemwmain                                              # Lemma W, own search
# seed, seconds, nodes each side, least t
$D/thm1 5 540 73 71 & $D/thm1 21 120 72 70 & $D/thm1 22 120 60 60 &
# seed, seconds, letter of v (1 leaf, 2 leg, 3 forked)
$D/thm2 11 540 1 & $D/thm2 12 540 2 & $D/thm2 13 540 3 & wait
