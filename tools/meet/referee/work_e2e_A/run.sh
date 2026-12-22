#!/bin/sh
# Everything in e2e_A.md, about four minutes on 4 cores.  Tables go to $OUT, outside the repository.
export OUT=${OUT:-/tmp/e2e_A}; mkdir -p $OUT; cd "$(dirname "$0")"
g++ -O3 -march=native -o $OUT/enum enum.cpp; g++ -O3 -march=native -o $OUT/legs2 legs2.cpp; E=$OUT/enum
$E slots 16 > $OUT/slots.txt & $E zero 14 > $OUT/zero.txt & $E wit 11 > $OUT/wit.txt & wait
for M in 1 2 3 4 5 6 7 8 9 10 11 12; do $E two $M 99 2 2 > $OUT/two_$M.txt; $E two $M 2 1 1 > $OUT/one_$M.txt; $E two $M 2 2 4 > $OUT/legs_$M.txt; done
python3 small.py 14 > $OUT/small.out & python3 corv.py 14 > $OUT/corv.out & python3 two.py > $OUT/two.out & python3 wall.py x > $OUT/wall.out & wait
python3 pairs.py 9 0 2 > $OUT/p0.out & python3 pairs.py 9 1 2 > $OUT/p1.out & python3 towers.py 1 > $OUT/t1.out & python3 towers.py 2 > $OUT/t2.out & wait
for M in 13 14 15 16 17 18 20; do $OUT/legs2 $M 5; done > $OUT/legs2.out &
$E one 17 7 2272055397804902888 > $OUT/b17.out & $E one 18 12 16443322103015865339 > $OUT/b18.out & $E one 18 11 2624420115086910268 > $OUT/b16_leaf.out & wait
python3 ask.py > $OUT/ask.out; cat $OUT/*.out
