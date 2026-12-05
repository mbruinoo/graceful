# check.py -- independent checks for longstems (shares no code with stemsearch.cpp).
#   python3 check.py sol FILE...     verify every "SOL K A M lab0 lab1 ..." line is a growth placement of S(K,A,M)
#   python3 check.py brute K A M C   plain DFS (no symmetry reduction) for growth placements of S(K,A,M) with
#                                    the centre at label 0 (C=centre0) or with the fixed opening (C=open); prints count
# Vertex numbering (same convention as stemsearch, re-derived here): 0 = centre; stem j level i (1..A, A = hub)
# = 1 + j(A+M) + i-1; leaves of stem j = 1 + j(A+M) + A + t.
import sys
sys.setrecursionlimit(10000)

def tree(K, A, M):
    n = 1 + K * (A + M); E = []
    for j in range(K):
        b = 1 + j * (A + M)
        E.append((0, b))
        for i in range(A - 1): E.append((b + i, b + i + 1))
        for t in range(M): E.append((b + A - 1, b + A + t))
    return n, E

def is_growth(K, A, M, lab):
    """lab[v] = label of vertex v.  True iff bijection to 0..m, lengths all distinct, and longest-first order
    adds exactly one fresh vertex per edge (first edge: both endpoints)."""
    n, E = tree(K, A, M); m = n - 1
    if sorted(lab) != list(range(n)): return False, 'not a bijection'
    lens = {}
    for a, b in E:
        L = abs(lab[a] - lab[b])
        if L in lens: return False, 'repeated length %d' % L
        lens[L] = (a, b)
    if sorted(lens) != list(range(1, m + 1)): return False, 'lengths'
    placed = set(lens[m])
    if {lab[x] for x in placed} != {0, m}: return False, 'first edge'
    for L in range(m - 1, 0, -1):
        a, b = lens[L]
        if (a in placed) == (b in placed): return False, 'length %d not one-fresh' % L
        placed |= {a, b}
    return True, 'ok'

def brute(K, A, M, mode):
    n, E = tree(K, A, M); m = n - 1
    adj = [[] for _ in range(n)]
    for a, b in E: adj[a].append(b); adj[b].append(a)
    lab = [-1] * n; used = [False] * (m + 1); cnt = [0]
    def put(v, x): lab[v] = x; used[x] = True
    def rem(v): used[lab[v]] = False; lab[v] = -1
    def rec(L):
        if L == 0: cnt[0] += 1; return
        for u in range(n):
            if lab[u] < 0: continue
            for w in adj[u]:
                if lab[w] >= 0: continue
                for x in (lab[u] + L, lab[u] - L):
                    if 0 <= x <= m and not used[x]:
                        put(w, x); rec(L - 1); rem(w)
    if mode == 'centre0':
        put(0, 0)
        for w in adj[0]:          # first edge centre - v1, v1 at m
            put(w, m); rec(m - 1); rem(w)
    else:
        hub = A; put(hub, 0); L = m
        for t in range(M): put(hub + 1 + t, L); L -= 1
        prev = 0
        for i in range(A - 1, -1, -1):
            v = i if i else 0
            x = prev + L if prev + L <= m and not used[prev + L] else prev - L
            put(v, x); prev = x; L -= 1
        rec(L)
    return cnt[0]

if __name__ == '__main__':
    if sys.argv[1] == 'sol':
        bad = 0; tot = 0
        for fn in sys.argv[2:]:
            for line in open(fn):
                w = line.split()
                if not w or w[0] != 'SOL': continue
                K, A, M = map(int, w[1:4]); lab = list(map(int, w[4:]))
                ok, why = is_growth(K, A, M, lab); tot += 1
                if not ok: bad += 1; print('BAD', K, A, M, why)
        print('checked', tot, 'bad', bad)
    else:
        K, A, M = map(int, sys.argv[2:5]); print(K, A, M, sys.argv[5], 'count', brute(K, A, M, sys.argv[5]))
