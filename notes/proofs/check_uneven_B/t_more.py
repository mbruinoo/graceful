import sys, random, time, math
import check as C, t_big as B
mode = sys.argv[1]; lim = float(sys.argv[2]); r = random.Random(5); t0 = time.time(); j = 0
def go(h, Mg, L, seed, **o):
    adj = C.tree3(h); return C.number(adj, [0], C.split(adj, [0]), Mg, L, seed=seed, **o)
if mode == 'adverse':                       # the worst orders and cuts that the lemmas allow, to press on 22, 11, 137
    C.ADV = True; big = 0
    while time.time()-t0 < lim:
        k = 1+j % 6; m = 2**(k-1); N = r.choice([100, 160]); q = r.choice([3, 8]); mix = r.random()
        h = [[m if r.random() < mix else 2*m-1 for _ in range(r.randint(q, 2*q))] for _ in range(N)]; x = go(h, 6, 1e9, j); j += 1; big += x['R']
    print(f"adverse: {j} trees, {big} with groups")
if mode == 'families':                      # loads that sit on a quarter of the hubs: they must become families of their own
    two = 0
    while time.time()-t0 < lim:
        h = [[5]*r.randint(4, 5) for _ in range(300)]+[[40]*r.randint(2, 3)+[5]*4 for _ in range(130)]; r.shuffle(h)
        x = go(h, 8, 2.5, j); two += x['R'] > 1; j += 1
        if j < 4: print({k: v for k, v in x.items() if k != 'num'}); h2 = go(h, 8, 1e9, j); print("   same tree, all hubs in one family:", h2['R'], "families", h2['groups'], "|W|", h2['W'], "error", h2['err'])
    print(f"families: {j} trees, {two} with two or more")
if mode == 'lemmas':                        # order, signs, Lemma 1 alone
    import numpy as np
    while time.time()-t0 < lim:
        D = r.randint(1, 6); n = r.randint(2, 60); g = np.random.default_rng(j); V = g.random((n, D))**r.choice([.2, 1, 6])*g.choice([-1, 1], (n, D)); V -= V.mean(0); V /= np.abs(V).max()
        o = C.order(V.copy()); assert sorted(o) == list(range(n)); a = np.abs(np.cumsum(V[o], 0)).max(); assert a <= D+1e-6; C.mx("order / D", a/D)
        s = C.signs(V); a = np.abs(np.cumsum(V*s[:, None], 0)).max(); assert a <= 2*D+1e-6; C.mx("signs / 2D", a/2/D)
        c = r.randint(1, 3); N = r.randint(20, 80); Z = [np.array([[int(r.paretovariate(.6)) if r.random() < .5 else 0] for _ in range(N)])]
        for k in range(1, c+1): f = [min(10**5, int(r.paretovariate(.4))) if r.random() < .4 else 0 for _ in range(N)]; Z.append(np.array([[a, sum(r.randint(2**(k-1), 2**k-1) for _ in range(min(a, 50)))+max(0, a-50)*2**(k-1)] for a in f]))
        ntot = max(int(max(q.sum() for q in Z)), N)+1; L = r.choice([1.5, 3, 6, 12]); S = C.family(Z, range(N), L, ntot)
        for q in Z:                         # the claim, for random functions and the two entries
            q = q[S] if S else q[:0]
            for _ in range(10):
                y = np.array([r.gauss(0, 1) for _ in range(q.shape[1])]); y = y if r.random() < .5 or len(y) == 1 else np.array([-r.uniform(.5, 1)*2, 1.]); v = (q@y)**2
                if len(v): assert v.max() <= L*v.mean()*(1+1e-6)+1e-9
        j += 1
    print(f"lemmas: {j} random instances each")
if mode == 'controls':
    h = B.loads('split', 400, 6, r); a = [go(h, 20, 1e9, 1), go(h, 20, 1e9, 1, noorder=True, nosigns=True), go(h, 20, 1e9, 1, nofill=True)]
    print("control, hubs of two kinds: full plan / no order, no signs / steps of equal length: errors", [x['err'] for x in a], "groups", [x['groups'] for x in a])
    h = [[4]*(i % 7+2) + [r.randint(16, 31) for _ in range(3)] for i in range(330)]; h.sort(key=len)
    a = [go(h, 12, 1e9, 1), go(h, 12, 1e9, 1, noorder=True, nosigns=True), go(h, 12, 1e9, 1, nofill=True)]
    print("control, growing hubs:          full plan / no order, no signs / steps of equal length: errors", [x['err'] for x in a], "groups", [x['groups'] for x in a])
print(dict(C.ST)); print({k: round(v, 3) for k, v in C.MX.items()})
