"""overlap.py : trees that are in both classes ("evenly leafed" = some spine word in W(2); "one side" = some spine word in S).
Bound: in a W(2) word of such a tree the interior bare nodes are on one side, except possibly the first and last interior letter. The others form a stretch in which all count with the same sign, so there are at most 2 of them,
so at most 4 interior bare nodes, at most 5 runs of at most 3 leafed nodes: at most 15*2 + 4 + 2 = 36 nodes. All such words are listed here, so the list is complete for all sizes."""
from collections import Counter
from itertools import combinations
def S(w): return len({k % 2 for k in range(1, len(w) - 1) if w[k] == "0"}) < 2
def W2(w):
    if "000" in w or "1111" in w: return False
    p = [0]
    for i, c in enumerate(w): p.append(p[-1] + ((1 if i % 2 else -1) if c == "0" else 0))
    return max(p) - min(p) <= 2
def canon(w):  # spine running from leaf to leaf
    if w[0] == "1": w = "00" + w[1:]
    if w[-1] == "1": w = w[:-1] + "00"
    return min(w, w[::-1])
def readings(a):
    for x in ({a, "1" + a[2:]} if a[:2] == "00" else {a}):
        for y in ({x, x[:-2] + "1"} if x[-2:] == "00" and len(x) > 3 else {x}): yield y
trees = {}
for L in range(3, 22):
    for z in range(5):
        for I in combinations(range(1, L - 1), z):
            m = ["1"] * L
            for i in I: m[i] = "0"
            for f in "01":
                for l in "01":
                    m[0] = f; m[-1] = l; w = "".join(m)
                    if W2(w) and any(S(r) for r in readings(canon(w))): trees[canon(w)] = L + w.count("1")
c = Counter(trees.values()); print("trees in both classes, by size:", dict(sorted(c.items())), "largest", max(c))
