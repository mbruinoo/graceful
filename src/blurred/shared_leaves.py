"""Plan of EXACT_SPLIT.md section 2, run on real trees: cut, order, sides, pair the leaf streams, fill, round, number.
Order and sides are greedy and the rounding is by quantiles with a random start, so this tests the PLAN, not the constants."""
import sys, math, random
import numpy as np

def fill(S, boxes, g=1.0):
    """The z>0 with z_i = g + z_i * sum_{J containing i} w_J/Z_J; J=(a,b) = steps a..b-1. Damped Newton on a concave function."""
    a = np.array([b[0] for b in boxes], int); b = np.array([x[1] for x in boxes], int); w = np.array([x[2] for x in boxes], float)
    z = np.full(S, (g*S+w.sum())/S)
    if len(boxes) == 0: return z
    for it in range(400):
        c = np.concatenate([[0], np.cumsum(z)]); Z = c[b]-c[a]; r = w/Z
        d = np.zeros(S+1); np.add.at(d, a, r); np.add.at(d, b, -r)
        grad = np.cumsum(d)[:S]+g/z-1
        res = np.abs(grad*z).max()
        if res < 1e-9*max(1, z.max()): break
        q = r/Z; H = np.zeros((S+1, S+1))
        np.add.at(H, (a, a), q); np.add.at(H, (b, b), q); np.add.at(H, (a, b), -q); np.add.at(H, (b, a), -q)
        H = H.cumsum(0).cumsum(1)[:S, :S]
        # variables log z: scale for conditioning
        A = H*np.outer(z, z)+g*np.eye(S); st = np.linalg.solve(A, grad*z)
        def F(t):
            y = z*(1+t*st); c = np.concatenate([[0], np.cumsum(y)])
            return float((w*np.log(c[b]-c[a])).sum()+g*np.log(y).sum()-y.sum())
        top = min(1e6, .99/max(1e-300, -st.min())) if st.min() < 0 else 1e6
        lo, hi = 0., min(top, 1.)
        if res > 1e-3*z.max():                      # F is concave on the line: bracket, then golden section
            while hi*2 < top and F(hi*2) > F(hi): hi *= 2
            hi = min(top, hi*2)
            for _ in range(25):
                m1 = lo+.382*(hi-lo); m2 = lo+.618*(hi-lo)
                if F(m1) < F(m2): lo = m1
                else: hi = m2
        z = z*(1+hi*st)
    assert res < 1e-5*max(1, z.max()), res
    return z

def number(par, leaves, X, E, rng, order=True, sides=True, share=True):
    """par: inner tree (par[0]=None, parents first); leaves[v]. Returns numbers of inner nodes, leaf (number, hub) list, info."""
    N = len(par); L = sum(leaves); n = N+L
    inU = [False]*N
    def cut(om):
        cnt = [0]*N; lf = [0]*N
        for v in range(N-1, -1, -1):
            if inU[v]: continue
            cnt[v] += 1; lf[v] += leaves[v]
            if cnt[v] > X or lf[v] > om: inU[v] = True
            elif v and not inU[par[v]]: cnt[par[v]] += cnt[v]; lf[par[v]] += lf[v]
    C = L
    while True:
        cut(C/E); C2 = sum(leaves[v] for v in range(N) if not inU[v])
        if C2 >= C/2 or C2 == 0: C = C2; break
        C = C2
    U = [v for v in range(N) if inU[v]]
    kids = [[] for _ in range(N)]
    for v in range(1, N): kids[par[v]].append(v)
    pieces = []
    for v in range(N):
        if not inU[v] and (v == 0 or inU[par[v]]):
            st, out = [(v, 1)], []
            while st:
                x, s = st.pop(); out.append((x, s)); st += [(y, -s) for y in kids[x] if not inU[y]]
            pieces.append(out)
    k = len(pieces); rng.shuffle(pieces)
    vec = np.array([[len(p)/X, sum(leaves[x] for x, _ in p)*E/max(C, 1)] for p in pieces]).reshape(k, 2)
    if order and k:
        dev = vec-vec.mean(0); left = np.ones(k, bool); cur = np.zeros(2); seq = []
        for _ in range(k):
            m = np.abs(cur+dev).max(1); m[~left] = 1e18; j = int(m.argmin()); left[j] = False; cur += dev[j]; seq.append(j)
        pieces = [pieces[j] for j in seq]
    elif k: pieces.sort(key=lambda p: -sum(leaves[x] for x, _ in p))
    steps, start, cur = [], [], np.zeros(3)
    for p in pieces:
        v = np.array([1, sum(s for _, s in p)/X, sum(s*leaves[x] for x, s in p)*E/max(C, 1)])
        sg = (1 if np.abs(cur+v).max() <= np.abs(cur-v).max() else -1) if sides else 1
        cur += sg*v; start.append(len(steps)); steps += [(x, s*sg) for x, s in p]
    S = len(steps); n1 = n-len(U)
    # streams: +1 = low, -1 = high
    boxes, law = [], {}
    cU = sum(leaves[u] for u in U)
    def solo(i, w): boxes.append((i, S, w)); law.setdefault(i, []).append((i, S, w, 'solo'))
    if S:
        if cU: boxes.append((0, S, cU))
        lo = [[i, leaves[x]] for i, (x, s) in enumerate(steps) if s > 0 and leaves[x]]
        hi = [[i, leaves[x]] for i, (x, s) in enumerate(steps) if s < 0 and leaves[x]]
        i = j = 0
        while share and i < len(lo) and j < len(hi):
            m = min(lo[i][1], hi[j][1]); a, b = lo[i][0], hi[j][0]; J = (min(a, b), max(a, b))
            boxes.append((*J, 2*m)); law.setdefault(a, []).append((*J, m, 'pair')); law.setdefault(b, []).append((*J, m, 'pair'))
            lo[i][1] -= m; hi[j][1] -= m; i += lo[i][1] == 0; j += hi[j][1] == 0
        for q, w in lo[i:]+hi[j:]: solo(q, w)
        z = fill(S, boxes); T = np.concatenate([[0], np.cumsum(z)])
        assert abs(T[-1]-n1) < 1e-3*n1, (T[-1], n1)
    items = []            # (time, kind, side, node, hub)
    for i, (x, s) in enumerate(steps): items.append((T[i]-1e-9, 0, s, x, None))
    def spread(hub, own, parts, c):     # quantiles of the hub's law; sides: opposite in a pair box, alternating in a solo box
        phi = rng.random(); alt = rng.random() < .5; tot = 0; q = 0
        for (t0, t1, w, kind) in parts:
            while q < c and q+phi < tot+w-1e-12:
                t = t0+(t1-t0)*(q+phi-tot)/w
                if kind == 'pair': sd = -own
                else: alt = not alt; sd = 1 if alt else -1
                items.append((t, 1, sd, None, hub)); q += 1
            tot += w
        assert q == c, (q, c)
    for i, (x, s) in enumerate(steps):
        if leaves[x]: spread(x, s, [(T[a], T[b], w, kd) for a, b, w, kd in law[i]], leaves[x])
    for u in U:
        if leaves[u]: spread(u, 1, [(0, n1, leaves[u], 'solo')], leaves[u])
    items.sort(key=lambda t: (t[0], t[1]))
    lab = [None]*N; p = 0; q = n-1; lf = []
    for u in U: lab[u] = p; p += 1
    for t, kd, sd, x, h in items:
        if sd > 0: v = p; p += 1
        else: v = q; q -= 1
        if kd == 0: lab[x] = v
        else: lf.append((v, h))
    assert p == q+1
    assert sorted(lab+[v for v, _ in lf]) == list(range(n))
    return lab, lf, dict(U=len(U), k=k, n=n, N=N, start=start)

def error(par, lab, lf, n):
    c = np.zeros(n+1, int)
    for v in range(1, len(par)): c[abs(lab[v]-lab[par[v]])] += 1
    for v, h in lf: c[abs(v-lab[h])] += 1
    assert c[0] == 0 and c.sum() == n-1
    return int(np.abs(np.cumsum(c)[:n]-np.arange(n)).max())

def trees(N, avg, rng):
    """inner trees whose open width is large, or random; leaf counts equal, random, very uneven"""
    s = int(N**.5)
    shapes = {"star": [None]+[0]*(N-1),
              "root, legs of 2": [None]+[0 if i % 2 else i-1 for i in range(1, N)],
              "root, sqrt N stars": [None]+[0 if i <= s else 1+(i % s) for i in range(1, N)],
              "path": [None]+list(range(N-1)),
              "random": [None]+[rng.randrange(v) for v in range(1, N)],
              "3 levels": [None]+[(v-1)//max(2, round(N**(1/3))) for v in range(1, N)]}
    for nm, par in shapes.items():
        ch = [0]*N
        for v in range(1, N): ch[par[v]] += 1
        for law in ("equal", "skew", "geometric"):
            if law == "equal": c = [avg]*N
            elif law == "skew":
                w = [rng.paretovariate(.8) for _ in range(N)]; t = sum(w); c = [int(avg*N*x/t) for x in w]
            else:
                c = [int(avg*N/8*2**(-8*i/s)) for i in range(N)]; rng.shuffle(c)
            c = [max(c[v], 0 if ch[v] else 1) for v in range(N)]
            yield nm, law, par, c

if __name__ == "__main__":
    if len(sys.argv) < 2: sys.exit('usage: shared_leaves.py N,average_leaves ...   (see shared_leaves.sh)')
    print(f"{'inner tree':20s}{'leaves':10s}{'N':>6s}{'n':>9s}{'|U|':>5s}{'k':>6s} error  sqrtN  sqrt n | no order, no sides, no sharing")
    for N, avg in [tuple(map(int, a.split(','))) for a in sys.argv[1:]]:
        for nm, law, par, c in trees(N, avg, random.Random(N+avg)):
            r = []
            for kw in ({}, dict(order=False), dict(sides=False), dict(share=False)):
                b = None
                for X, E in ((2*N**.5, N**.5/3), (N**.5, N**.5/2)):
                    lab, lf, inf = number(par, c, X, E, random.Random(1), **kw); e = error(par, lab, lf, inf['n'])
                    if b is None or e < b[0]: b = (e, inf)
                r.append(b)
            e, inf = r[0]
            print(f"{nm:20s}{law:10s}{N:6d}{inf['n']:9d}{inf['U']:5d}{inf['k']:6d}{e:6d}{N**.5:7.0f}{inf['n']**.5:8.0f} | "+" ".join(f"{x[0]:6d}" for x in r[1:]), flush=True)
