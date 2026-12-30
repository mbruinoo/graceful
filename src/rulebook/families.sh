#!/bin/sh
# structured trees: ./families.sh FLAGS SECONDS   (a miss means "not found")
python3 - <<'PY' > /tmp/fam.$$
def spider(legs):
    E, n = [], 1
    for L in legs:
        p = 0
        for _ in range(L):
            E.append(f"{p}-{n}"); p = n; n += 1
    return E
def binary(n): return [f"{(i-1)//2}-{i}" for i in range(1, n)]
def comb(k): return [f"{i}-{i+1}" for i in range(k-1)] + [f"{i}-{k+i}" for i in range(k)]
for name, e in [("spider 2x8", spider([2]*8)), ("spider 2x12", spider([2]*12)), ("spider 3x6", spider([3]*6)), ("spider 3x9", spider([3]*9)),
                ("spider 4x6", spider([4]*6)), ("spider 1..6", spider(range(1, 7))), ("binary 15", binary(15)), ("binary 31", binary(31)), ("comb 24", comb(12))]:
    print(name, "|", " ".join(e))
PY
while IFS='|' read -r name e; do echo "$1 $name: $(./state "$1" tree "$e" "$2")"; done < /tmp/fam.$$
rm /tmp/fam.$$
