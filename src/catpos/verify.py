"""verify.py a b beta j FILE LO : independent check, written from the statement, of the certificates found by request.cpp: each line "w v t P Q J : places".  Also counts lines per size.  LO = smallest size counted."""
import sys
from collections import Counter
a, b, be, j = map(int, sys.argv[1:5]); C = Counter(); bad = 0
for l in open(sys.argv[5]):
    q, p = l.split(":"); w, v, t, P, Q, J = q.split(); v, t, P, Q, J = map(int, (v, t, P, Q, J)); p = p.split()
    if p in (["open"], ["none"]): print("not found:", l.strip()); continue
    p = list(map(int, p)); L = len(w); side = [i % 2 for i in range(L)]; E = [(i, i + 1) for i in range(L - 1)]; k = L
    for i in range(L):
        if w[i] == "1": E.append((i, k)); side.append(1 - i % 2); k += 1
    f = [side.count(0), side.count(1)]
    ok = len(p) == k and J == j and p[v] == t and all(sorted(p[u] for u in range(k) if side[u] == s) == list(range(f[s])) for s in (0, 1)) and sorted(p[x] + p[y] for x, y in E) == list(range(k - 1))
    def win(u, c): return c == 0 or (c == 1 and p[u] >= J) or (c == 2 and p[u] < f[side[u]] - J)
    ok = ok and win(0, P) and win(L - 1, Q); C[k] += 1; bad += not ok
print("checked", sum(C.values()), "wrong", bad, dict(sorted(C.items())))
