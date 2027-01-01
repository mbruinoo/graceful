#!/bin/sh
# usage: ./run.sh [builddir]  -- one thread, under two minutes
cd "$(dirname "$0")" || exit 1
B=${1:-$(mktemp -d)}; export PYTHONDONTWRITEBYTECODE=1
g++ -O2 -o "$B/table" table.cpp || exit 1
g++ -O2 -o "$B/miss" miss.cpp || exit 1
for ab in "3 3" "4 3" "4 4"; do for rule in 0 1; do "$B/table" $ab $rule -1; done; done
echo "each row of the table damaged in turn (ids 0..12 = E3.1 ... I4.4); every id must fail on (4,3) or (4,4)"
for i in 0 1 2 3 4 5 6 7 8 9 10 11 12; do for ab in "4 3" "4 4"; do echo "damaged $i on $ab: $("$B/table" $ab 0 $i | grep failures)"; done; done
python3 shifts.py "$B/miss"
