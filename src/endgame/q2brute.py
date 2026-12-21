"""q2brute.py "EDGES" w v : over ALL graceful lines of the tree, is there one where v has a sorted-gap (T2) slot such
that after a leaf on v there, w has a T2 slot?  (Q2(w,v) without the buildability requirement.)"""
import sys, itertools
E = [tuple(map(int, e.split("-"))) for e in sys.argv[1].split()]; w, v = int(sys.argv[2]), int(sys.argv[3])
n = max(max(e) for e in E) + 1
def slots(line, edges, x):
    """gaps g at which a new leaf on vertex x is a graceful insert (T2), by direct test"""
    m = len(line); pos = {u: i for i, u in enumerate(line)}; out = []
    for g in range(m + 1):
        p = {u: (i if i < g else i + 1) for u, i in pos.items()}
        L = {abs(p[a] - p[b]) for a, b in edges} | {abs(g - p[x])}
        if len(L) == m and max(L) == m: out.append(g)
    return out
found = 0; lines = 0
for perm in itertools.permutations(range(n)):
    if len({abs(perm[a] - perm[b]) for a, b in E}) != n - 1: continue
    lines += 1; line = [0] * n
    for u in range(n): line[perm[u]] = u
    for g in slots(line, E, v):
        L2 = line[:g] + [n] + line[g:]
        if slots(L2, E + [(v, n)], w): found += 1
print("graceful lines", lines, "lines+slot with Q2(w,v):", found)
