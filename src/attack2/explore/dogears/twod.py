"""Task (3): candidate 2-D ("hanging") pictures of a partial growth placement.

For every growth placement on n vertices (labels 0..m) and every time t (after t+1 brackets),
condense: used labels renumbered 0..t+1 (x-coordinate). Each candidate gives every used vertex a
y-coordinate and a rule turning an edge vector (dx, dy) into a "length". The picture is *graceful at
time t* if the t+1 lengths are exactly 1..t+1.

  A  author, literal per vertex: y = -1 if the vertex is a foot of a bracket with positive debt, else 0;
     length = dx - |dy|
  C  one row per unit of the hanging bracket's own debt: y(v) = -debt of the bracket that brought v in
     (0 for labels 0 and m); length = dx - |dy|
  C2 same heights, Euclidean squared length dx^2 + dy^2 (only distinctness is tested)
  P  cumulative hanging (a tree potential): y(0)=y(m)=0, y(new) = y(partner) - debt(bracket);
     length = dx - |dy|.  Also records whether every vertex only ever rises.
  S  the tape drawn as a staircase path: y(v) = number of unused labels left of v, x = condensed;
     length = dx + dy - |S_t|   (taxicab minus the number of unused labels)
Usage: python3 -B twod.py 10
"""
import sys
from collections import Counter

def placements(n):
    m = n - 1
    used = [False] * (m + 1); used[0] = used[m] = True
    br = [(0, m, None)]
    def rec(k):
        if k == 0:
            yield list(br); return
        for x in range(1, m):
            if used[x]: continue
            for y in (x - k, x + k):
                if 0 <= y <= m and used[y]:
                    used[x] = True; br.append((min(x, y), max(x, y), x))
                    yield from rec(k - 1)
                    br.pop(); used[x] = False
    yield from rec(m - 1)

def main(n):
    m = n - 1
    tot = Counter(); okAll = Counter(); nplac = 0; rises = True; potmin = 0
    for P in placements(n):
        nplac += 1
        good_all = Counter({k: True for k in "A C C2 P S".split()})
        prevP = {}
        for t in range(m):
            S = set(range(1, m)) - {b[2] for b in P[1:t + 1]}
            usedl = sorted(set(range(m + 1)) - S)
            cx = {v: i for i, v in enumerate(usedl)}
            def debt(e):
                a, b, _ = e
                return sum(1 for s in S if s < a or s > b)
            br = P[:t + 1]
            d = [debt(e) for e in br]
            want = list(range(1, t + 2))
            # heights
            yA = {v: 0 for v in usedl}
            for e, de in zip(br, d):
                if de > 0: yA[e[0]] = -1; yA[e[1]] = -1
            yC = {0: 0, m: 0}
            yP = {0: 0, m: 0}
            for e, de in zip(br[1:], d[1:]):
                x = e[2]; y = e[0] if e[1] == x else e[1]
                yC[x] = -de
                yP[x] = yP[y] - de
            yS = {v: sum(1 for s in S if s < v) for v in usedl}
            L = {}
            L["A"] = sorted(cx[b] - cx[a] - abs(yA[a] - yA[b]) for a, b, _ in br)
            L["C"] = sorted(cx[b] - cx[a] - abs(yC[a] - yC[b]) for a, b, _ in br)
            L["C2"] = sorted((cx[b] - cx[a]) ** 2 + (yC[a] - yC[b]) ** 2 for a, b, _ in br)
            L["P"] = sorted(cx[b] - cx[a] - abs(yP[a] - yP[b]) for a, b, _ in br)
            L["S"] = sorted(cx[b] - cx[a] + yS[b] - yS[a] - len(S) for a, b, _ in br)
            for k in L:
                ok = (len(set(L[k])) == len(L[k])) if k == "C2" else (L[k] == want)
                tot[k, ok] += 1
                if not ok: good_all[k] = False
            for v in yP:
                if v in prevP and yP[v] < prevP[v]: rises = False
                potmin = min(potmin, yP[v])
            prevP = yP
        for k in good_all:
            okAll[k] += good_all[k]
    print(f"n={n} placements={nplac}")
    for k in "A C C2 P S".split():
        T = tot[k, True] + tot[k, False]
        print(f"  {k:2s}: graceful (C2: distinct) at {tot[k, True]}/{T} (placement,time) pairs; at every time in {okAll[k]}/{nplac} placements")
    print(f"  P: every vertex only rises over time: {rises}; deepest hanging row reached: {potmin}")

if __name__ == "__main__":
    for a in sys.argv[1:]:
        main(int(a))
