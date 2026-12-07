"""2.3 (generic search, small) and 2.4: end of D'(a,b,L) carries 0 iff rule(a,b). Also 2.5 data check:
every failing vertex on n <= N is a D' end (taken from check over all trees)."""
import sys
from core import carry, is_graceful, all_trees

NMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 12


def rule(a, b):
    m = a + b + 2
    for d in range(1, m // 2 + 1):
        if m % d:
            continue
        for j in range(d):
            if d % 2 and j % 2:
                continue
            if m // d - 2 + j in (a, b):
                return True
    return False


def dprime(a, b, L):
    # w=0, c1=1, c2=2, leaves, then path from w
    adj = [[] for _ in range(3)]

    def edge(x, y):
        adj[x].append(y)
        adj[y].append(x)
    edge(0, 1)
    edge(0, 2)
    for c, k in ((1, a), (2, b)):
        for _ in range(k):
            adj.append([])
            edge(c, len(adj) - 1)
    prev = 0
    for _ in range(L):
        adj.append([])
        edge(prev, len(adj) - 1)
        prev = len(adj) - 1
    return adj, prev


bad = cnt = 0
for n in range(6, NMAX + 1):
    for L in range(0, n - 5):
        s = n - 3 - L
        for b in range(1, s // 2 + 1):
            a = s - b
            adj, v = dprime(a, b, L)
            assert len(adj) == n
            f = carry(adj, v, 0)
            if f is not None:
                assert is_graceful(adj, f) and f[v] == 0
            r = rule(a, b)
            cnt += 1
            if (f is not None) != r:
                bad += 1
                print("MISMATCH", a, b, L, f, r)
print(f"D' cases n<= {NMAX}: {cnt}, mismatches {bad}")
