#!/bin/sh
# usage: sh run.sh DIR   (DIR outside the repository; one thread, about 15 minutes)
set -e
S=$(cd "$(dirname "$0")" && pwd); D=$(mkdir -p "$1" && cd "$1" && pwd)
export PYTHONPATH="$S" PYTHONDONTWRITEBYTECODE=1
g++ -O3 -march=native -o "$D/scan" "$S/scan.cpp"
python3 "$S/rests.py" "$D"
cd "$D"
cat rests[1-7].txt > all.txt; cat rests[2-4].txt > s4.txt; cat rests[2-5].txt > s5.txt
# every k = 1..40, whole search (rests of 7: k <= 20 here)
for r in 2 3 4 5 6; do ./scan first 1 40 < rests$r.txt > first$r.txt; done
./scan first 1 20 < rests7.txt > first7a.txt
# rests of 7, k = 21..40: numbers near the two ends first, then the whole search for what is left
SKIP=skip.txt ./scan first 21 40 9 < rests7.txt > w7.txt
python3 "$S/left.py" . w7.txt
SKIP=skipnext.txt ./scan first 21 40 < rests7.txt > full7.txt
(cat first7a.txt; grep found w7.txt; cat full7.txt) > first7.txt   # a "none" of the windowed pass is not a failure
python3 "$S/report.py" . first2.txt first3.txt first4.txt first5.txt first6.txt first7.txt
# large k: near the ends, then near fractions of N for what is left
BIG=""
for k in 100 101 1000 1001; do
  SKIP=skip.txt ./scan first $k $k 9 < all.txt > big$k.txt
  python3 "$S/left.py" . big$k.txt
  SKIP=skipnext.txt FRAC=6 timeout 150 ./scan first $k $k 5 < all.txt > fr$k.txt || true
  python3 "$S/left.py" . big$k.txt fr$k.txt
  SKIP=skipnext.txt FRAC=4 timeout 500 ./scan first $k $k 3 < all.txt > g$k.txt || true
  python3 "$S/left.py" . big$k.txt fr$k.txt g$k.txt
  SKIP=skipnext.txt ./scan first $k $k 2 < all.txt > last$k.txt
  echo "k=$k: labelled $(cat big$k.txt fr$k.txt g$k.txt | grep -c found), not found by the last pass: $(grep -vc found last$k.txt || true)"
  BIG="$BIG big$k.txt fr$k.txt g$k.txt"
done
# all labellings (rests to 5), the seven cases without a fixed-offset pattern, patterns, checks
./scan count 1 40 < s4.txt > cnt4.txt
./scan list 40 40 < s5.txt > list5_40.txt; ./scan list 41 41 < s5.txt > list5_41.txt
FILES="first2.txt first3.txt first4.txt first5.txt first6.txt first7.txt $BIG list5_40.txt list5_41.txt"
python3 "$S/patterns.py" . $FILES
python3 "$S/lack.py" .
echo "labellings of these at k = 40 with every number within 12 of an end: $(./scan list 40 40 12 < lack.txt | wc -l)"
./scan list 28 40 < lack.txt > listlack.txt
python3 "$S/residues.py" . listlack.txt
python3 "$S/tables.py" .
python3 "$S/verify.py" . $FILES listlack.txt
python3 "$S/check.py" . cnt4.txt
