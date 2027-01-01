"""Lemma 3 (rotation), leaves and paths: carried out on scarce random ports, every spoiled value counted exactly, against the count of the text."""
import random
from collections import Counter
rnd = random.Random(8)
COL = {3: [(1,0),(2,0),(2,1)], 4: [(1,0),(2,0),(3,0),(2,1),(3,2),(1,3)]}
def run(n, s, K, dens):
    cols = COL[n]; h = len(cols); act = {}
    def active(c, t):
        if (c, t) not in act: act[c, t] = rnd.random() < dens
        return act[c, t]
    # requests: s rows of ports, entries shuffled inside each column
    req = [[] for _ in cols]; seen = set()
    while len(req[0]) < s:
        p = [0]+[rnd.randint(-K//2, K//2) for _ in range(n-1)]; e = [p[u]-p[v] for u, v in cols]
        if any((c, x) in seen for c, x in enumerate(e)): continue
        for c, x in enumerate(e): seen.add((c, x)); act[c, x] = True; req[c].append(x)
    S = [0]+[sum(req[c]) for c in range(n-1)]      # columns 0..n-2 are point - 0
    X = []
    for c in range(h):
        pool = req[c][:]; rnd.shuffle(pool); tot = sum(pool); err = 0; o = []     # err*s = s*prefix - i*tot
        for i in range(s):
            k = next((j for j, x in enumerate(pool) if err == 0 or (s*x-tot)*err <= 0)); x = pool.pop(k); o.append(x); err += s*x-tot
            assert abs(err) <= 2*K*s
        X.append(o)
    pre = [[sum(o[:i]) for i in range(s+1)] for o in X]
    fl = [[i*a//s for a in S] for i in range(s+1)]
    # entries as (column, {(i,point):coef}, const); free numbers (i, point), i mod s
    ent = []
    def form(c, i, sg, f, k):
        u, v = cols[c]
        for p, q in ((u, 1), (v, -1)):
            if p: f[(i % s, p)] = f.get((i % s, p), 0)+sg*q
        return k+sg*(fl[i][u]-fl[i][v])
    def T(c, i, sg, f): return form(c, i, sg, f, 0)-sg*pre[c][i]
    def put(a, b, f, k):                           # difference a-b as entry of its column
        for c, (u, v) in enumerate(cols):
            if (u, v) == (a, b): return ent.append((c, {z: w for z, w in f.items() if w}, k)) or len(ent)-1
            if (u, v) == (b, a): return ent.append((c, {z: -w for z, w in f.items() if w}, -k)) or len(ent)-1
    rows = []; Y = {}
    for i in range(s):
        r = []
        for c, (u, v) in enumerate(cols):
            f = {}; k = form(c, i+1, 1, f, 0); k = form(c, i, -1, f, k); Y[c, i] = put(u, v, f, k); r.append(Y[c, i])
        rows.append(r)
    rot = []
    for c, (p, q) in enumerate(cols):
        o = [z for z in range(n) if z not in (p, q)]; r = o[0]; t = o[1] if n == 4 else None
        for i in range(s):
            f = {}; k = T(c, i, 1, f); a = {'pr': put(p, r, f, k), 'qr': put(q, r, f, k-X[c][i])}
            if t is not None:
                f2 = {}; k2 = T(c, i+1, -1, f2); a['pt'] = put(p, t, f2, k2); a['qt'] = put(q, t, f2, k2-X[c][i])
                f3 = dict(f2)
                for z, w in f.items(): f3[z] = f3.get(z, 0)-w
                a['rt'] = put(r, t, f3, k2-k)
            rot.append((c, i, p, q, r, t, a))
    var = [(i, p) for i in range(s) for p in range(1, n)]; order = {z: j for j, z in enumerate(var)}
    inc = {z: [] for z in var}
    for j, (c, f, k) in enumerate(ent):
        assert f
        for z in f: inc[z].append(j)
    assert max(len(v) for v in inc.values()) <= (24 if n == 4 else 8)
    last = [max(order[z] for z in f) for c, f, k in ent]
    val = {}; used = set(seen); got = {}; worst = 0; least = 1.0; R = K//10
    ev = lambda j: ent[j][2]+sum(w*val[z] for z, w in ent[j][1].items())
    for zi, z in enumerate(var):
        # pairs still to come whose difference ends in z
        eqs = []
        for a in inc[z]:
            others = {b for y in ent[a][1] if order[y] > zi for b in inc[y]} if last[a] > zi else set(inc[z])
            for b in others:
                if b != a and ent[b][0] == ent[a][0]:
                    d = dict(ent[a][1])
                    for y, w in ent[b][1].items(): d[y] = d.get(y, 0)-w
                    d = {y: w for y, w in d.items() if w}; assert d
                    if max(order[y] for y in d) == zi: eqs.append((d, ent[a][2]-ent[b][2]))
        bad = set()
        for d, k in eqs:
            k += sum(w*val[y] for y, w in d.items() if y != z)
            if k % d[z] == 0: bad.add(-k//d[z])
        now = [j for j in inc[z] if last[j] == zi]
        for j in now:                               # used ports of that column
            c, f, k = ent[j]; k += sum(w*val[y] for y, w in f.items() if y != z)
            for (c2, t) in used:
                if c2 == c: bad.add((t-k)*f[z])
        bad = {b for b in bad if abs(b) <= R}
        assert len(eqs) <= (576 if n == 4 else 64) and len(bad) <= (24 if n == 4 else 8)*len(used)+576
        worst = max(worst, len(bad)/(1200*(s+3)+576)); ok = []
        for u in rnd.sample(range(-R, R+1), 2*R+1):         # first good value in random order
            if u in bad: continue
            val[z] = u
            if all(active(ent[j][0], ev(j)) for j in now): ok.append(u); break
        if not ok: return None
        val[z] = rnd.choice(ok)
        for j in now:
            x = ev(j); assert abs(x) < 6*K and (ent[j][0], x) not in used; used.add((ent[j][0], x)); got[j] = x
    # balance: freed ports minus entries of final rows = the requests, and freed rows are rows
    bal = Counter()
    def isrow(d): 
        pot = [0]+[d[c] for c in range(n-1)]; return all(d[c] == pot[u]-pot[v] for c, (u, v) in enumerate(cols))
    for r in rows:
        d = {ent[j][0]: got[j] for j in r}; assert isrow(d)
        for it in d.items(): bal[it] += 1
    for c, i, p, q, r, t, a in rot:
        d = {ent[j][0]: got[j] for j in a.values()}; d[c] = X[c][i]; assert isrow(d)
        for it in d.items(): bal[it] += 1
        pot = [0]+[d[x] for x in range(n-1)]; pot[p] += got[Y[c, i]]-X[c][i]
        for c2, (u, v) in enumerate(cols): bal[c2, pot[u]-pot[v]] -= 1
    bal = {k: v for k, v in bal.items() if v}
    assert bal == {k: 1 for k in seen}
    return len(ent)/s, worst
for n, s, K, dens in ((3,3,2000,.6),(3,4,2000,.6),(3,25,40000,.6),(3,80,60000,.6),(4,3,40000,.75),(4,4,40000,.75),(4,5,40000,.75),(4,25,100000,.8),(4,60,150000,.85)):
    r = [run(n, s, K, dens) for _ in range(3)]; ok = [x for x in r if x]
    print('leaf' if n == 3 else 'path', f's={s:3d}: {len(ok)} of 3 finished, exact;', f'further entries per request row {ok[0][0]:.0f}; spoiled values at most {max(x[1] for x in ok):.3f} of the text\'s count' if ok else '', flush=True)
