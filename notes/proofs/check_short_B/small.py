"""Many groups, small data. (1) sections 5, 6 on random wanted counts; (2) controls; (3) (C) by listing all numberings of small trees, sums."""
import sys, random, itertools, math
from collections import Counter
from group import *
r = random.Random(11); ok = True
GR = [(2,), (3,), (4,), (5,), (6,), (7,), (8,), (9,), (10,), (12,), (2, 2), (2, 4), (3, 3), (2, 6), (2, 3), (4, 3), (2, 5), (2, 2, 2), (2, 2, 3), (4, 2), (3, 4), (2, 2, 2, 2), (4, 4)]
def flat(k, T, e):
    c = [T//k+(i < T % k) for i in range(k)]
    for _ in range(e*k): i, j = r.randrange(k), r.randrange(k); c[i] += 1; c[j] -= 1
    return c
def data(A, d, brk=0):
    k, g = A.k, A.g; q = r.randrange(300*g*k, 350*g*k); h = [0]*q
    if d == 2:
        c = -(-q//(4*g)); h = [min(i//c+1, g+1) % (g+1) for i in range(q)]
    z = [i % k if i % 3 else r.randrange(k) for i in range(q)]; r.shuffle(z); N = flat(k, q, 2); M = flat(k, d*q, 2)
    sz = A.sum(z); n = A.wsum(enumerate(N)); w = A.wsum((A.e[i], c) for i, c in Counter(h).items())
    need = A.sub[n][sz] if d == 1 else A.sub[A.sub[A.mul(2, n)][A.mul(2, sz)]][w]; need = A.add[need][brk]
    x = A.sub[need][A.wsum(enumerate(M))]; M[0] -= 1; M[x] += 1; return N, M, z, h
def right(A, N, M, z, h, d, y):
    c = Counter(A.sub[a][b] for a, b in zip(y, z)); R = range(A.k)
    if d == 2: c.update(A.sub[A.sub[a][b]][A.e[i]] for a, b, i in zip(y, z, h))
    return [y.count(i) for i in R] == N and [c[i] for i in R] == M
n = 0
for D in GR:
    A = Grp(*D)
    for t in range(6 if A.k < 12 else 2):
        a = data(A, 1); ok &= right(A, *a, 1, leaves(A, *a[:3], r)); a = data(A, 2); ok &= right(A, *a, 2, two(A, *a, r)); n += 2
print('(1)', n, 'random wanted counts in', len(GR), 'groups', 'x'.join(map(str, GR[17])), 'and others, up to 16 elements: all right:', ok)
f = [0, 0, 0, 0]
for D in GR:
    A = Grp(*D)
    if A.k > 9: continue
    a = data(A, 1, brk=1); f[1] += 1
    try: leaves(A, *a[:3], r)
    except ValueError: f[0] += 1
    if any(x % 2 == 0 for x in D):
        a = data(A, 2); f[3] += 1
        try: two(A, *a, r, flip=1)
        except ValueError: f[2] += 1
print('(2) controls: (C) broken fails %d of %d; the other option in step 4 fails %d of %d' % tuple(f)); ok &= f[0] == f[1] and f[2] == f[3]
seen = Counter()
for t in range(300):
    A = Grp(*r.choice([(2, 2), (3,), (4,), (2,)])); k = A.k; n = r.randrange(6, 9 if k == 4 else 10); p = [None]+[r.randrange(max(0, v-2), v) for v in range(1, n)]; nb = [[] for _ in p]
    for v in range(1, n): nb[v].append(p[v]); nb[p[v]].append(v)
    I = [u for u in range(n) if len(nb[u]) == 2 and all(len(nb[v]) == 2 for v in nb[u])]
    if not I: continue
    u = I[0]; v, w = nb[u]; h = r.randrange(A.g+1); R = [x for x in range(n) if x not in (u, w)]; hit = Counter()
    for xs in itertools.product(range(k), repeat=len(R)):
        x = [0]*n
        for a, b in zip(R, xs): x[a] = b
        x[w] = A.sub[x[v]][A.e[h]]                    # z = -x(v), -x(w) = z + e_h
        hit[A.wsum((x[a], len(nb[a])-2) for a in range(n) if a != u)] += 1
    ok &= len(hit) == k and len(set(hit.values())) == 1; seen[len(I) > 0] += 1
print('(3) left side of (C) uniform on A, all numberings,', seen[True], 'small trees:', ok); ok &= seen[True] > 30
sys.exit(not ok)
