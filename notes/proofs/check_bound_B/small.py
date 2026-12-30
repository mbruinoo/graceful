"""Small sizes. (1) the swap lemma on lopsided data; (2) (C) by listing: probability exactly 1/k for two-neighbour free nodes, at least 1/k for leaves,
and never a solution without it; (3) sections 5, 6 on random wanted counts not from trees, k = 2..14; (4) controls."""
import sys, random, itertools
from collections import Counter
from steps import *
r = random.Random(7); ok = True; most = 0
for t in range(4000):
    k = r.randrange(2, 16); D = r.randrange(1, 150); f = lambda: [int(k*r.random()**p) for _ in range(D)]
    p = r.choice((1, 2, 4)); ys = f(); p = r.choice((1, 2, 4)); ls = f()
    if t % 2: ys.sort(); ls.sort()
    y2, K, n = swap(ys, ls, k, r); ok &= sorted(y2) == sorted(ys); most = max(most, n)
print('(1) swap lemma: 4000 cases, never stuck, up to', most, 'swaps'); f = {max(Counter((y-l) % 2 for y, l in zip(p, (0, 1))).values()) for p in itertools.permutations((0, 1))}
print('    control: the bound max(beta, beta\') is false (k = 2, y = l = {0, 1}): least possible', min(f)); ok &= min(f) == 2
# (2) trees with chosen free nodes, all numberings of the rest
def tree(n): return [None]+[r.randrange(max(0, v-2), v) for v in range(1, n)]
def reach(k, p, I, x, col):
    """can the numbers of I be chosen so that all counts are as wanted?"""
    n = len(p); m = n-1; N = [n//k+(i < n % k) for i in range(k)]; M = [m//k+(1 <= i <= m % k) for i in range(k)]
    for ys in itertools.product(range(k), repeat=len(I)):
        for u, y in zip(I, ys): x[u] = y
        if [x.count(i) for i in range(k)] == N:
            c = [0]*k
            for v in range(1, n): d = (x[v]-x[p[v]])*(1 if col[v] == col[I[0]] else -1); c[d % k] += 1
            if c == M: return True
    return False
tot = Counter(); no = Counter()
while tot['two'] < 12 or tot['leaf'] < 12:
    k = r.choice((2, 3, 4)); n = r.randrange(6, 10); p = tree(n); nb = [[] for _ in p]; col = [0]*n
    for v in range(1, n): nb[v].append(p[v]); nb[p[v]].append(v); col[v] = 1-col[p[v]]
    kind = 'two' if r.random() < .5 else 'leaf'
    I = [u for u in range(n) if len(nb[u]) == 2 and all(len(nb[v]) == 2 for v in nb[u])][:1] if kind == 'two' else [u for u in range(n) if len(nb[u]) == 1]
    I = [u for u in I if col[u] == col[I[0]]] if I else []
    if not I or tot[kind] >= 12: continue
    R = [u for u in range(n) if u not in I]; h = r.randrange(2); hit = 0; top = col[I[0]]; S = (n*(n-1)//2) % k; d = len(nb[I[0]])
    if kind == 'two': v, w = nb[I[0]]; R.remove(w)
    for xs in itertools.product(range(k), repeat=len(R)):
        x = [0]*n
        for a, b in zip(R, xs): x[a] = b
        if kind == 'two': x[w] = (x[v]+h) % k
        C = (sum((len(nb[a])*(1 if col[a] == top else -1)-d)*x[a] for a in range(n) if a not in I)+(d-1)*S) % k == 0; hit += C
        if (not C or r.random() < .05): got = reach(k, p, I, x, col); no[kind, C, got] += 1; ok &= C or not got
    pr = hit*k/k**len(R); ok &= pr == 1 if kind == 'two' else pr >= 1; tot[kind] += 1
print('(2) (C): 12 + 12 trees, all numberings of R; k P(C) = 1 (two neighbours), >= 1 (leaves); solutions without (C):', no['two', False, True]+no['leaf', False, True], 'of', no['two', False, False]+no['leaf', False, False], '; with (C) some exist:', no['two', True, True]+no['leaf', True, True] > 0); ok &= no['two', True, True]+no['leaf', True, True] > 0
# (3) random wanted counts
def data(k, d, brk=0):
    q = r.randrange(300*k, 400*k); h = [int(d == 2 and i < q//4) for i in range(q)]; z = [(i % k if i % 3 else r.randrange(k)) for i in range(q)]; r.shuffle(z)
    def flat(T, e):
        c = [T//k+(i < T % k) for i in range(k)]
        for _ in range(e*k): i, j = r.randrange(k), r.randrange(k); c[i] += 1; c[j] -= 1
        return c
    N = flat(q, 2); M = flat(d*q, 2); need = (d*sum(y*c for y, c in enumerate(N))-d*sum(z)-sum(h)+brk) % k
    e = (need-sum(l*c for l, c in enumerate(M))) % k; M[0] -= 1; M[e] += 1; return N, M, z, h
def right(k, N, M, z, h, d, y):
    c = Counter((a-b) % k for a, b in zip(y, z)); c.update((a-b-g) % k for a, b, g in zip(y, z, h)) if d == 2 else None
    return [y.count(i) for i in range(k)] == N and [c[i] for i in range(k)] == M
n = 0
for k in range(2, 12):
    for t in range(12):
        N, M, z, h = data(k, 1); ok &= right(k, N, M, z, h, 1, leaves(k, N, M, z, r)[0]); N, M, z, h = data(k, 2); ok &= right(k, N, M, z, h, 2, two(k, N, M, z, h, r)[0]); n += 2
print('(3) sections 5 and 6 on', n, 'random wanted counts, k = 2..11: all right:', ok)
# (4) controls
c = [0, 0, 0]
for t in range(60):
    k = r.choice((2, 4, 6, 8)); N, M, z, h = data(k, 2)
    try: two(k, N, M, z, h, r, wrong=True)
    except ValueError: c[0] += 1
    k = r.randrange(2, 9); N, M, z, h = data(k, 1, brk=1)
    try: leaves(k, N, M, z, r)
    except ValueError: c[1] += 1
c[2] = sum(hall(list(z), 4) is None for z in itertools.product(range(4), repeat=4) if sum(z) % 4 == 0); x = sum(hall(list(z), 4) is not None for z in itertools.product(range(4), repeat=4) if sum(z) % 4)
print('(4) controls: even k with the other number of moves fails %d of 60; (C) broken fails %d of 60; Hall, k = 4: %d failures with sum 0, %d successes without' % (*c, x)); ok &= c == [60, 60, 0] and x == 0
sys.exit(not ok)
