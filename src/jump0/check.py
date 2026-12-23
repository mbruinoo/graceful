"""Independent check of census.cpp and repair.cpp, nothing shared: every choice of positions, no pruning.  python3 check.py 7 [cap]"""
import sys, itertools
from collections import defaultdict
n = int(sys.argv[1]); cap = int(sys.argv[2]) if len(sys.argv) > 2 else 99; N = n - 1
def nb(p):
    A = [set() for _ in range(n)]
    for k, i in enumerate(p, 1): A[i].add(i + k); A[i + k].add(i)
    return A
def tree(A):
    s, q = {0}, [0]
    for x in q:
        for y in A[x]:
            if y not in s: s.add(y); q.append(y)
    return len(s) == n
def code(A, x=0, p=None): return "(" + "".join(sorted(code(A, y, x) for y in A[x] if y != p)) + ")"
def rehangs(A):
    out = set()
    for x in range(n):
        for y in list(A[x]):
            if y < x: continue
            B = [set(a) for a in A]; B[x].discard(y); B[y].discard(x); s, q = {x}, [x]
            for u in q:
                for w in B[u]:
                    if w not in s: s.add(w); q.append(w)
            for u in s:
                for w in set(range(n)) - s:
                    B[u].add(w); B[w].add(u)
                    if max(map(len, B)) <= cap: out.add(code(B))
                    B[u].discard(w); B[w].discard(u)
    return out
S = {}
for p in itertools.product(*[range(n - k) for k in range(1, n)]):
    A = nb(p)
    if tree(A) and max(map(len, A)) <= cap: S[p] = code(A)
seen, comp = set(), []
for p in S:
    if p in seen: continue
    q = [p]; seen.add(p)
    for u in q:
        for k in range(N):
            for i in range(n - k - 1):
                w = u[:k] + (i,) + u[k + 1:]
                if w in S and w not in seen: seen.add(w); q.append(w)
    comp.append(len(q))
by = defaultdict(list)
for p, c in S.items(): by[c].append(p)
tot = cnt = 0; F = {}
for c, L in by.items():
    for t in rehangs(nb(L[0])):
        if t == c or t not in by: continue
        h = [min(sum(a != b for a, b in zip(p, q)) for q in by[t]) for p in L]; tot += sum(h); cnt += len(h); F[c, t] = max(h)
print("labellings", len(S), "rooted trees", len(by), "components", sorted(comp, reverse=True)[:4], "| pairs", cnt, "mean repair %.3f" % (tot / cnt))
