"""Section 2 on random trees; and whole small trees: with (C) the wanted counts are reached, without (C) never. The law of the free nodes is listed exactly."""
import sys, random
from groups import G, tree, adj, colour, free
r = random.Random(5); ok = True; least = 9
def test(a):
    d, I = free(a); n = len(a); S = set()
    for u in I:
        assert len(a[u]) == d
        if d == 2: N = {u, *a[u]}; assert not N & S; S |= N
    assert len({colour(a)[u] for u in I}) == 1; return len(I)/n
for t in range(3000): least = min(least, test(adj(tree(r.randrange(10, 400), r, t % 3))))
path = adj([None]+list(range(17))); v = test(path); least = min(least, v)
print('q/n at least %.4f on 3001 trees (needed 1/18 = %.4f); control: the path of 18 nodes breaks q >= n/17: %s' % (least, 1/18, v < 1/17)); ok &= least >= 1/18-1e-12 and v < 1/17
def balanced(g, n, m, d):
    if len(g.mod) == 1 and g.signed: return [n//g.k+(i < n % g.k) for i in range(g.k)], [m//g.k+(1 <= i <= m % g.k) for i in range(g.k)]
    N = [n//g.k+(i < n % g.k) for i in range(g.k)]; M = N[:]; M[0] -= 1; return N, M
res = {}
for t in range(150):
    mod, signed = [((2,), 1), ((3,), 1), ((4,), 1), ((2, 2), 0), ((3,), 0)][t % 5]; g = G(*mod); g.signed = signed; k = g.k; tab = g.sub() if signed else g.add
    a = adj(tree(r.randrange(60, 90) if k == 4 else r.randrange(90, 140), r, t % 2+1)); n = len(a); d, I = free(a); c = colour(a); I = I[:22 if k < 4 else 13]; top = c[I[0]]; J = set(I)
    if d == 1 and any(sum(len(a[u]) == 1 for u in a[v]) >= k for v in range(n)): continue
    N, M = balanced(g, n, n-1, d); sig = lambda C: tuple(sum(x*e[i] for x, e in zip(C, g.el)) % mm for i, mm in enumerate(g.mod)); sN, sM = sig(N), sig(M)
    for want in (True, False):
        hit = 0; tries = 0
        while tries < 60 and not hit:
            x = [r.randrange(k) for _ in range(n)]
            s = tuple(sum((len(a[u])*(1 if c[u] == top or not signed else -1)-d)*g.el[x[u]][i] for u in range(n) if u not in J) % mm for i, mm in enumerate(g.mod))
            if (s == tuple((p-d*q) % mm for p, q, mm in zip(sM, sN, g.mod))) != want: continue
            tries += 1; t0 = N+M; t0 = t0[:]
            for u in range(n):
                if u not in J: t0[x[u]] -= 1
                if c[u] == top and u not in J:
                    for v in a[u]: t0[k+tab[x[u]][x[v]]] -= 1
            if min(t0) < 0: continue
            S = {tuple(t0)}                            # what is still wanted; each free node takes one off at 1 + d places
            for u in I:
                S2 = set()
                for w in S:
                    for y in range(k):
                        z = list(w); z[y] -= 1
                        for v in a[u]: z[k+tab[y][x[v]]] -= 1
                        if min(z) >= 0: S2.add(tuple(z))
                S = S2
            hit = bool(S)
        q = res.setdefault((mod, 'differences' if signed else 'sums', want), [0, 0, 0]); q[0] += hit; q[1] += 1; q[2] += tries
for key in sorted(res, key=str): h, N, T = res[key]; print(key[0], key[1], '(C) true :' if key[2] else '(C) false:', h, 'of', N, 'trees reach the wanted counts,', T, 'draws'); ok &= (h >= .9*N) if key[2] else h == 0
sys.exit(not ok)
