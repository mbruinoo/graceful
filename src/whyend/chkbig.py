# chkbig.py CHAINFILE [near]: independent check of chains (replay format written by --chain) against rule BIG, no shared code.
# Every line graceful; each step only inserts 1 or 2 new dots, each joined to exactly one OLD dot; old dots keep their order; and the
# smallest branch among placed dots >= the largest among missing dots, branches taken from a centroid (either centroid if two).
# With "near": every two-dot step must be a near-miss (some order: after the first dot the lengths are D twice, D+1 missing, new bracket D,
# and the second new bracket has length D+2 in the final line).
import sys
near = len(sys.argv) > 2; ok = bad = two = 0; seen = set()
def check(T, n, steps, start):
    adj = [set() for _ in range(n)]
    for a, b in T: adj[a].add(b); adj[b].add(a)
    def size(c, p): return 1 + sum(size(y, c) for y in adj[c] if y != p)
    cen = [v for v in range(n) if max(size(y, v) for y in adj[v]) * 2 <= n]
    par = {}
    def branch(r):
        S = {}
        def f(c, p): S[c] = 1 + sum(f(y, c) for y in adj[c] if y != p); return S[c]
        f(r, -1); return S
    B = [branch(r) for r in cen]
    def lens(L):
        pos = {v: i for i, v in enumerate(L)}; return sorted(abs(pos[a] - pos[b]) for a, b in T if a in pos and b in pos)
    def big(L): return any(min(S[v] for v in L) >= max([S[v] for v in range(n) if v not in L], default=0) for S in B)
    L = list(start); 
    if lens(L) != [1] or not big(L): return 'start'
    nt = 0
    for st in steps:
        old = list(L); 
        for s, v in sorted(st): L.insert(s, v)
        if len(set(L)) != len(L) or [v for v in L if v in old] != old: return 'order'
        for s, v in st:
            if L[s] != v or len(adj[v] & set(old)) != 1 or adj[v] & {w for _, w in st}: return 'leaf'
        if lens(L) != list(range(1, len(L))): return 'graceful'
        if not big(L): return 'big'
        if len(st) == 2:
            nt += 1
            if near:
                good = False
                for x, y in ((st[0][1], st[1][1]), (st[1][1], st[0][1])):
                    M = [v for v in L if v != y]; pos = {v: i for i, v in enumerate(M)}; P = {v: i for i, v in enumerate(L)}
                    D = abs(pos[x] - pos[next(iter(adj[x] & set(old)))]); D2 = abs(P[y] - P[next(iter(adj[y] & set(old)))])
                    want = sorted([d for d in range(1, len(M)) if d != D + 1] + [D]); good |= lens(M) == want and D2 == D + 2
                if not good: return 'near'
    return nt if len(L) == n else 'short'
for l in open(sys.argv[1]):
    p = l.split()
    if p[0] == 'TREE': n = int(p[2]); e = list(map(int, p[4:])); T = list(zip(e[::2], e[1::2])); steps = []
    elif p[0] == 'START': start = tuple(map(int, p[1:]))
    elif p[0] in 'LD': steps.append([tuple(map(int, x.split(':'))) for x in p[1:]])
    elif p[0] == 'END':
        r = check(T, n, steps, start)
        if isinstance(r, str): bad += 1; print('BAD', r, T)
        else: ok += 1; two += r; seen.add(tuple(T))
print(sys.argv[1], 'chains ok', ok, 'distinct trees', len(seen), 'bad', bad, 'two-dot steps', two)
