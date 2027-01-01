#!/bin/sh
# Referee A, notes/gluing_cases.md.  sh run.sh DIR  (DIR: a build folder outside the repository).  One thread, one step at a time.
# About 40 minutes in all; each step stays under 9 minutes.
set -e
D=${1:?give a build folder outside the repository}; H=$(cd "$(dirname "$0")" && pwd); mkdir -p "$D"; cd "$H"
export PYTHONDONTWRITEBYTECODE=1
g++ -O2 -o "$D/scan" scan.cpp
python3 dump.py 13 > "$D/trees13.txt"
awk '$1<=12' "$D/trees13.txt" > "$D/trees12.txt"
echo "== rule 1 built and verified"; python3 rules.py rule1
echo "== rule 2 built and verified"; python3 rules.py rule2
echo "== legs, items 3, 4, parity, enough leaves"; python3 rules.py small
echo "== counts of the table rows, to 12 nodes"; "$D/scan" rows < "$D/trees12.txt"
echo "== pushing on all pairs, glued tree to 13 nodes"; "$D/scan" pairs < "$D/trees13.txt"
echo "== brief item 3: T labellings that leave out one or two lengths"; "$D/scan" holes < "$D/trees13.txt"
echo "== two stars"; python3 dstar.py
echo "== section 3"; python3 nearest.py
echo "== row 8 again: the writer's left-over trees, rule 2 on any labelling of T + 2 leaves"
sed 's/none < 30/none < 1000/' "$H/../../../../src/glue/cases/cover.cpp" > "$D/cover_all.cpp"
g++ -O2 -std=c++17 -o "$D/cover_all" "$D/cover_all.cpp"; "$D/cover_all" 12 > "$D/cover12.txt"
for n in 4 5 6 7 8 9 10 11 12; do
  printf 'n=%s: ' $n; awk -v n=$n '$0 ~ "^n="n" " {f=1;next} /^n=/{f=0} f' "$D/cover12.txt" | python3 leftover.py
done
