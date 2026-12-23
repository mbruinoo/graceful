"""vcert.py < certificate of base.cpp : checks every found labelling from the definition: "word v t P Q J pl pr : places" (spine nodes in order, then leaves)."""
import sys
from collections import Counter
C = Counter(); bad = 0; op = Counter()
for l in sys.stdin:
    q, a = l.split(" :"); w, *r = q.split(); v, t, P, Q, J, pl, pr = map(int, r); L = len(w); n = L + w.count("1"); a = a.split()
    if a in (["open"], ["none"]): op[n] += 1; continue
    p = list(map(int, a)); lv = [i for i in range(L) if w[i] == "1"]; edges = [(i, i + 1) for i in range(L - 1)] + [(i, L + k) for k, i in enumerate(lv)]; side = [i % 2 for i in range(L)] + [1 - i % 2 for i in lv]; f = [side.count(0), side.count(1)]
    ok = len(p) == n and sorted(zip(side, p)) == [(0, k) for k in range(f[0])] + [(1, k) for k in range(f[1])] and {p[a] + p[b] for a, b in edges} == set(range(n - 1)) and p[v] == t
    for u, c, d in ((0, P, pl), (L - 1, Q, pr)): ok = ok and (c != 1 or p[u] >= J) and (c != 2 or p[u] < f[side[u]] - J) and (d < 0 or p[u] % 2 == d)
    C[n] += 1; bad += not ok
print("labellings checked", sum(C.values()), "wrong", bad, dict(sorted(C.items()))); print("demands not found", dict(sorted(op.items())))
