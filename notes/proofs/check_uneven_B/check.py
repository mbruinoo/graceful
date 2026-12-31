"""Own check for uneven_B_31dec.md, written from that page. Every inequality is asserted with the page's constants; only the hub terms
(M, D, L are far larger than any tree here) and the rounding error rho are replaced by their measured values."""
import sys, math, random, bisect, collections
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu
TINY = 1e-6
ADV = False
ST = collections.Counter(); MX = collections.defaultdict(float)
def mx(k, v): MX[k] = max(MX[k], float(v))

# ---------- section 2: order and signs, the real algorithms of the lemmas ----------
def move(x, V, lo, hi, free):
    """move x along a relation among V[free] until one more coordinate is lo or hi"""
    A = V[free].T; _, _, vt = np.linalg.svd(A, full_matrices=True); g = vt[-1]
    assert np.abs(A@g).max() < 1e-7*(1+np.abs(A).max())
    t = min(((hi-x[i])/gi if gi > 0 else (lo-x[i])/gi) for i, gi in zip(free, g) if abs(gi) > 1e-12)
    for i, gi in zip(free, g): x[i] += t*gi
    for i in free:
        if x[i] < lo+1e-9: x[i] = lo
        if x[i] > hi-1e-9: x[i] = hi
def order(V):
    """Lemma 2a. rows of V sum to 0"""
    n, D = V.shape
    if n <= D: return list(range(n))
    W = np.hstack([V, np.ones((n, 1))]); al = np.full(n, (n-D)/n); live = list(range(n)); out = []
    for k in range(n, D, -1):
        # want sum alpha = k-1-D, then a vertex
        s = al[live].sum()
        if k-1-D <= 0: al[:] = 0
        else: al[live] *= (k-1-D)/s
        while True:
            fr = [i for i in live if 0 < al[i] < 1]
            if len(fr) <= D+1: break
            move(al, W, 0., 1., fr[:D+2])
        z = min(live, key=lambda i: al[i]); assert al[z] < 1e-6, al[z]
        live.remove(z); out.append(z)
    return live+out[::-1]
def signs(V):
    n, D = V.shape; x = np.zeros(n); free = []
    for k in range(n):
        free.append(k)
        while len(free) > D:
            move(x, V, -1., 1., free[:D+1]); free = [i for i in free if abs(x[i]) < 1]
    for i in free: x[i] = 1. if x[i] >= 0 else -1.
    return x

# ---------- section 3: families ----------
def leverage(Z):
    U, s, _ = np.linalg.svd(Z.astype(float), full_matrices=False); r = int((s > s[0]*1e-10).sum()) if s[0] > 0 else 0
    return (U[:, :r]**2).sum(1), r
def family(Zs, idx, Lp, n):
    """Lemma 1 with any L: at most (4c+2) ln n * N/L + 2c+1 taken away"""
    S = list(idx); N = len(S); c = len(Zs)-1; gone = 0
    while S:
        h = np.zeros(len(S))
        for Z in Zs:
            if Z[S].any(): h = np.maximum(h, leverage(Z[S])[0])
        i = int(h.argmax())
        if h[i] <= Lp/N: break
        S.pop(i); gone += 1
    assert gone <= (4*c+2)*math.log(n)*N/Lp+2*c+1, "Lemma 1"
    mx("Lemma 1: taken away / bound", gone/((4*c+2)*math.log(n)*N/Lp+2*c+1))
    return S

# ---------- filling ----------
def fill(S, boxes):
    a = np.array([b[0] for b in boxes]+list(range(S))); b = np.array([x[1] for x in boxes]+list(range(1, S+1))); w = np.array([float(x[2]) for x in boxes]+[1.]*S)
    assert (b > a).all(), "empty box"
    c = np.arange(S+1)*w.sum()/S; f = lambda c: c[-1]-(w*np.log(c[b]-c[a])).sum()
    for it in range(500):
        Z = c[b]-c[a]; g = np.bincount(a, w/Z, S+1)-np.bincount(b, w/Z, S+1); g[-1] += 1; q = w/Z**2
        H = coo_matrix((np.r_[q, q, -q, -q], (np.r_[a, b, a, b], np.r_[a, b, b, a])), (S+1, S+1)).tocsc()[1:, 1:]
        st = np.r_[0, -splu(H).solve(g[1:])]; dec = -(g*st).sum()
        if dec < 1e-17*w.sum(): break
        t = min(1, .9/max(1e-300, -((st[b]-st[a])/Z).min())); f0 = f(c)
        while f(c+t*st) > f0-1e-4*t*dec+1e-12*abs(f0) and t > 1e-10: t /= 2
        c = c+t*st
    r = np.zeros(S+1); k = len(boxes); Z = c[b]-c[a]; np.add.at(r, a[:k], (w/Z)[:k]); np.add.at(r, b[:k], -(w/Z)[:k]); z = np.diff(c)
    assert np.abs(1+z*np.cumsum(r)[:S]-z).max() < 1e-4*z.max(), "filling"
    return c

# ---------- kids ----------
def divide(ws, F, target, m):
    """exactly F of ws (list of (w,key)) with total within m of target; None if impossible"""
    s = sorted(ws); N = len(s); assert 0 <= F <= N
    pick = list(range(F)); tot = sum(s[i][0] for i in pick); hi = sum(x[0] for x in s[N-F:])
    if F in (0, N):
        return ([s[i] for i in pick], [s[i] for i in range(N) if i not in set(pick)]) if abs(tot-target) <= m else None
    if not tot <= target <= hi: return None
    for i in range(F-1, -1, -1):                      # push the i-th chosen one up to its last place, step by step
        while pick[i] < N-F+i and tot < target: tot += s[pick[i]+1][0]-s[pick[i]][0]; pick[i] += 1
        if tot >= target: break
    if ADV:                                               # keep missing the target by as much as allowed
        for _ in range(200):
            i = random.randrange(F); a = pick[i]; st = set(pick); b = random.randrange(N)
            if b not in st and abs(tot+s[b][0]-s[a][0]-target) <= m and abs(tot+s[b][0]-s[a][0]-target) >= abs(tot-target): tot += s[b][0]-s[a][0]; pick[i] = b
    ch = set(pick); assert abs(tot-target) <= m
    return [s[i] for i in range(N) if i in ch], [s[i] for i in range(N) if i not in ch]
def even1(ws, val=lambda x: x[0]):
    """one-dimensional order lemma"""
    if not ws: return []
    mu = sum(map(val, ws))/len(ws)
    if ADV:                                               # the worst order the lemma allows: swing to +max dev, then to -max dev
        dv = max(abs(val(x)-mu) for x in ws); up = sorted((x for x in ws if val(x) >= mu), key=val); dn = sorted((x for x in ws if val(x) < mu), key=val, reverse=True); cur = 0; out = []; way = random.random() < .5
        while up or dn:
            if way and (not up or cur+val(up[-1])-mu > dv+1e-9): way = False
            elif not way and (not dn or cur+val(dn[-1])-mu < -dv-1e-9): way = True
            if (way and not up) or (not way and not dn): way = not way
            x = (up if way else dn).pop(); cur += val(x)-mu; out.append(x)
        assert abs(cur) < 1e-6*(1+abs(mu)*len(ws)); return out
    up = [x for x in ws if val(x) >= mu]; dn = [x for x in ws if val(x) < mu]; random.shuffle(up); random.shuffle(dn); cur = 0; out = []
    while up or dn:
        x = up.pop() if (cur <= 0 and up) or not dn else dn.pop(); cur += val(x)-mu; out.append(x)
    return out
def two_ends(ws):
    """pairs: order the pairs by their sums, then decide who is low"""
    ws = ws[:]; random.shuffle(ws); left = ws.pop() if len(ws) % 2 else None
    P = even1([(ws[2*i], ws[2*i+1]) for i in range(len(ws)//2)], lambda p: p[0][0]+p[1][0]); lo, hi, df = [], [], 0
    for a, b in P:
        if (df > 0) == (a[0] > b[0]): a, b = b, a
        lo.append(a); hi.append(b); df += a[0]-b[0]
    if left: lo.append(left)
    return lo, hi

C_RANK, C_LEAF = 22, 11                                      # the page's constants
def layer(k, lines, Lam, tau, F2, kidT, boxes_of, opt):
    """class k>=1. lines[e] = kids [(w,key)] in line order; Lam[b] planned leaves per end at tau[b], b=0..B (last stretch lone);
    F2[b] = planned number of kids of BOTH ends in stretch b. Fills kidT, boxes_of[key] = [(t0,t1,amount,'pair'/'lone')]."""
    B = len(tau)-2; m = 2**(k-1); inter = [[] for _ in range(B+1)]; piece = [[[], []] for _ in range(B+1)]; bord = set()
    for e in (0, 1):
        u = 0
        for w, key in lines[e]:
            lo, hi = u, u+w; u = hi; b0 = bisect.bisect_right(Lam, lo)-1; b1 = bisect.bisect_left(Lam, hi)-1
            assert b1 <= b0+1, "one kid over two borders"
            if b1 > b0:
                assert (b1, 'x') not in bord, "two border kids at one place"; bord.add((b1, 'x')); kidT[key] = tau[b1]
                piece[b0][e].append((lo-Lam[b0], Lam[b1]-Lam[b0], key, 'S')); piece[b1][e].append((0, hi-Lam[b1], key, 0))
            else: inter[b0].append((lo-Lam[b0], e, key)); piece[b0][e].append((lo-Lam[b0], hi-Lam[b0], key, 'i'))
        if B: assert u > Lam[B]
    for b in range(B+1):
        inter[b].sort(); S = len(inter[b])+1; pos = {key: j+1 for j, (_, _, key) in enumerate(inter[b])}
        P = [[(a, z, key, 0 if t == 0 else S if t == 'S' else pos[key]) for a, z, key, t in piece[b][e]] for e in (0, 1)]
        ln = [P[e][-1][1] if P[e] else 0 for e in (0, 1)]
        if b < B: assert ln[0] == ln[1] == Lam[b+1]-Lam[b], "leaf lines differ"
        else: assert abs(ln[0]-ln[1]) < 4*m
        i = j = 0; bx = []; own = []; L0 = min(ln)
        while i < len(P[0]) and j < len(P[1]):
            a = max(P[0][i][0], P[1][j][0]); z = min(P[0][i][1], P[1][j][1])
            if z > a:
                p, q = P[0][i][3], P[1][j][3]; assert p != q, "match of length zero"
                bx.append((min(p, q), max(p, q), 2*(z-a))); own.append((P[0][i][2], P[1][j][2]))
            if P[0][i][1] <= P[1][j][1]: i += 1
            else: j += 1
        for e in (0, 1):
            for a, z, key, p in P[e]:
                if z > max(a, L0): bx.append((p, S, z-max(a, L0))); own.append((key,))
        if not bx: continue
        c = fill(S, bx) if not opt.get('nofill') else np.arange(S+1.); H = tau[b+1]-tau[b]; Tm = tau[b]+H*c/c[-1]
        for key, p in pos.items(): kidT[key] = Tm[p]
        for (p, q, am), ow in zip(bx, own):
            for key in ow: boxes_of[key].append((Tm[p], Tm[q], am/len(ow), 'pair' if len(ow) == 2 else 'lone'))
        # leaves by time against plan: at step borders and (linear between) nowhere else
        if not opt.get('nofill'):
            tl = sum(x[2] for x in bx); lv = c-np.arange(S+1); d = np.abs(lv-tl*c/c[-1]).max()/2; mx("leaves per end against plan (11)", d); assert d <= C_LEAF+TINY
    # rank against plan, each end
    pl = np.r_[0, np.cumsum(F2)]/2
    for e in (0, 1):
        if lines[e]:
            T = np.array([kidT[key] for _, key in lines[e]]); assert (np.diff(T) >= -1e-7*tau[-1]).all(), "times not in line order"
            d = np.abs(np.interp(T, tau, pl)-np.arange(1, len(T)+1)).max(); mx("kid's rank against plan (22)", d)
            if not opt.get('nofill'): assert d <= C_RANK+TINY, d

def prefix_dev(A, B):
    """max over x of |#A<x - #B<x|"""
    A = np.sort(A); B = np.sort(B); x = np.r_[A, B]; r = 0
    for s in ('left', 'right'): r = max(r, np.abs(np.searchsorted(A, x, s)-np.searchsorted(B, x, s)).max()) if len(x) else 0
    return r

# ---------- the whole numbering ----------
def number(adj, U, hubs_info, Mg, Lp, seed=0, **opt):
    """adj: list of neighbour lists; U: list; hubs_info: list of (hub, contact in U, [(kid,[leaves])]). Mg = group size, Lp = L."""
    random.seed(seed); rng = random.Random(seed); n = len(adj); H = len(hubs_info); c = max(1, math.ceil(math.log2(n)-1e-12))
    f = np.zeros((H, c+1), int); l = np.zeros((H, c+1), int)
    for i, (_, _, ks) in enumerate(hubs_info):
        for _, lv in ks: k = len(lv).bit_length(); f[i, k] += 1; l[i, k] += len(lv)
    use = [k for k in range(c+1) if f[:, k].any()]; Zs = [f[:, [k]] if k == 0 else np.stack([f[:, k], l[:, k]], 1) for k in range(c+1)]
    # families, groups
    fams = []; av = list(range(H)); W = []
    while len(av) >= max(16*Mg, 8*c+4):
        S = family(Zs, av, Lp, n) if not opt.get('onefam') else av
        if len(S) < 8*Mg: break
        fams.append(S); ss = set(S); av = [i for i in av if i not in ss]
    W += av; plans = []
    for S in fams:
        cols = []; mats = []
        for k in use:
            Z = Zs[k][S].astype(float)
            if not Z.any(): continue
            Us, s, vt = np.linalg.svd(Z, full_matrices=False); r = int((s > s[0]*1e-10).sum()); u = Us[:, :r]*math.sqrt(len(S)); cols.append(u)
            mats += [u[:, [a]]*u[:, [b]] for a in range(r) for b in range(a, r)]
        X = np.hstack(cols+mats) if cols else np.zeros((len(S), 1)); od = order(X-X.mean(0)) if not opt.get('noorder') else sorted(range(len(S)), key=lambda i: f[S[i]].sum()+l[S[i]].sum())
        Q = (len(S)-Mg)//(4*Mg); body = od[Mg:Mg+4*Mg*Q]; Y = np.hstack([np.ones((len(S), 1)), X])
        G = [od[:Mg]]; sg = signs(Y[body]) if not opt.get('nosigns') else [(-1)**(j//(2*Mg)+1) for j in range(len(body))]
        for q in range(Q):
            ch = range(4*Mg*q, 4*Mg*(q+1)); G += [[body[j] for j in ch if sg[j] < 0], [body[j] for j in ch if sg[j] > 0]]
        W += [S[i] for i in od[Mg+4*Mg*Q:]]; plans.append([[S[i] for i in g] for g in G])
    # shares of whole groups; a family whose groups cannot be divided is sent to W (the proof's M excludes this)
    V = np.hstack([np.ones((H, 1), int), f, l]); good = []
    for G in plans:
        x = [V[G[0]].sum(0)]; ok = True; parts = []
        for b in range(1, len(G)):
            tot = V[G[b]].sum(0) if G[b] else 0*V[0]; xb = tot-x[-1]; ok &= bool((xb >= 0).all()); pb = {}
            for k in use:
                if not ok: break
                ws = [(len(lv), kid) for i in G[b] for kid, lv in hubs_info[i][2] if len(lv).bit_length() == k]
                if k == 0: pb[k] = (ws[:x[-1][1]], ws[x[-1][1]:]); ok &= len(ws) >= x[-1][1]; continue
                r = divide(ws, int(x[-1][1+k]), int(x[-1][2+c+k]), 2**(k-1))
                if r is None: ok = False
                else: pb[k] = r
                if ws and min(xb[1+k], x[-1][1+k]) < 8: ok = False
            if not ok: break
            x.append(xb); parts.append(pb)
        if ok: good.append((G, x, parts))
        else: ST['family sent to W: groups too small'] += 1; W += [i for g in G for i in g]
    u0 = len(U); s0 = u0+len(W); n1 = n-s0; num = {}; R = len(good)
    ST['numberings'] += 1; ST['with families'] += R > 0; ST['two or more families'] += R > 1; ST['all in U and W'] += n1 == 0
    for v in U: num[v] = len(num)
    for i in W: num[hubs_info[i][0]] = len(num)
    kidT = {}; end = {}; bx = collections.defaultdict(list); hubT = {}; items = []; e12 = 0; hubdev = 0; Dkid = 0; ncl = 0
    hubof = {kid: i for i, h in enumerate(hubs_info) for kid, _ in h[2]}; inW = set(W); lvs = {kid: lv for h in hubs_info for kid, lv in h[2]}
    for fam in good+([None] if n1 else []):
        if fam is None: G = x = parts = None; tau = [0., float(n1)]; B = 0; mem = W
        else:
            G, x, parts = fam; B = len(G)-1; ms = [int(q.sum()) for q in x]; nl = 2*sum(ms[:-1])+ms[-1]; tau = [0.]
            assert nl == sum(int(V[i].sum()) for g in G for i in g)
            for b in range(B+1): tau.append(tau[-1]+(2 if b < B else 1)*ms[b]*n1/nl)
            tau[-1] = float(n1); hubdev += max(int(q[0]) for q in x); mk = sum(map(len, G))
            for b, g in enumerate(G):
                for i in g: hubT[i] = tau[b]; end[hubs_info[i][0]] = b % 2; items.append((tau[b], 0, b % 2, hubs_info[i][0]))
            ts = np.array([tau[b] for b, g in enumerate(G) for _ in g]); sl = np.array([(n1-tau[b]/2) if b % 2 == 0 else tau[b]/2 for b, g in enumerate(G) for _ in g])
            e12 += prefix_dev(ts, sl)
        for k in use:
            lines = [[], []]
            if fam is None:
                ws = [(len(lv), kid) for i in W for kid, lv in hubs_info[i][2] if len(lv).bit_length() == k]
                if not ws: continue
                lines = list(two_ends(ws)); F2 = [len(ws)]; Lam = [0]
            else:
                if not any(f[i, k] for g in G for i in g): continue
                lines[1] += even1([(len(lv), kid) for i in G[0] for kid, lv in hubs_info[i][2] if len(lv).bit_length() == k])
                for b in range(1, B+1):
                    e = 1-b % 2; lines[e] += even1(parts[b-1][k][0])
                    if b < B: lines[e] += even1(parts[b-1][k][1])
                    else:
                        lo, hi = two_ends(parts[b-1][k][1]); lines[0] += lo; lines[1] += hi
                F2 = [2*int(q[1+k]) for q in x[:-1]]+[int(x[-1][1+k])]; Lam = [0]
                for q in x[:-1]: Lam.append(Lam[-1]+int(q[2+c+k]))
            ncl += 1
            for e in (0, 1):
                for _, kid in lines[e]: end[kid] = e
            if k == 0:
                pl = np.r_[0, np.cumsum(F2)]/2
                for e in (0, 1):
                    for r, (_, kid) in enumerate(lines[e]): kidT[kid] = float(np.interp(min(r+.5, pl[-1]), pl, tau))
            else: layer(k, lines, Lam, tau, F2, kidT, bx, opt)
            tg = []; sl = []
            for e in (0, 1):
                for _, kid in lines[e]:
                    i = hubof[kid]; th = 0. if i in inW else hubT[i]; eh = 0 if i in inW else end[hubs_info[i][0]]; T = kidT[kid]; tg.append(T)
                    sl.append((th+T)/2 if eh != e else n1-abs(T-th)/2)
            tg = np.round(np.array(tg)*1e6)/1e6; sl = np.round(np.array(sl)*1e6)/1e6
            d = prefix_dev(tg, sl); mx("kid edges, slots against tags, one class (137)", d)
            if not opt.get('nofill'): assert d <= 137
            Dkid += d
    for kid, T in kidT.items(): items.append((T, 1, end[kid], kid))
    # leaves: options by quantiles with a random start for each kid
    pt = {}; ltag = []; lslot = []; mass = []
    for kid, bs in bx.items():
        w = len(lvs[kid]); assert abs(sum(b[2] for b in bs)-w) < 1e-6; o = rng.random(); T = kidT[kid]; j = 0; acc = 0.; e = end[kid]
        cuts = []
        for t0, t1, am, kd in bs: cuts += [(t0, t1, am, 1-e)] if kd == 'pair' else [(t0, t1, am/2, 0), (t0, t1, am/2, 1)]
        for t0, t1, am, en in cuts:
            mass.append((t0, t1, am, en, e, T))
            while j < w and j+o < acc+am:
                y = t0+(t1-t0)*(rng.random() if opt.get('random') else (j+o-acc)/am); v = lvs[kid][j]; j += 1; items.append((y, 1, en, v)); ltag.append((y, en)); lslot.append((T+y)/2 if en != e else n1-abs(y-T)/2)
            acc += am
        while j < w: v = lvs[kid][j]; j += 1; y = cuts[-1][1]; en = cuts[-1][3]; items.append((y, 1, en, v)); ltag.append((y, en)); lslot.append((T+y)/2 if en != e else n1-abs(y-T)/2)
    rho = 0
    if ltag:
        A = np.array(mass); ya = np.array([t for t, _ in ltag]); ea = np.array([q for _, q in ltag]); sa = np.array(lslot)
        def fluid(x, a, b, w): return (w*np.clip((x[:, None]-a)/np.maximum(b-a, 1e-12), 0, 1)).sum(1)
        q = np.unique(np.r_[ya, A[:, 0], A[:, 1]]); q = q if len(q) < 500 else q[np.linspace(0, len(q)-1, 500).astype(int)]
        def dv(z, a, b, w, q):
            z = np.sort(z); fl = fluid(q, a, b, w); return max(np.abs(np.searchsorted(z, q-1e-7)-fl).max(), np.abs(np.searchsorted(z, q+1e-7)-fl).max())
        rho = max([dv(ya, A[:, 0], A[:, 1], A[:, 2], q)]+[dv(ya[ea == s], A[A[:, 3] == s][:, 0], A[A[:, 3] == s][:, 1], A[A[:, 3] == s][:, 2], q) for s in (0, 1)])
        opp = A[:, 3] != A[:, 4]; g = lambda t: np.where(opp, (A[:, 5]+t)/2, n1-np.abs(t-A[:, 5])/2); a, b = np.minimum(g(A[:, 0]), g(A[:, 1])), np.maximum(g(A[:, 0]), g(A[:, 1]))
        qs = np.linspace(0, n1, 400); laws = np.abs(fluid(qs, a, b, A[:, 2])-fluid(qs, A[:, 0], A[:, 1], A[:, 2])).max(); mx("leaf edges: slot law minus tag law, over n", laws/n)
        if not opt.get('nofill'): assert laws < 1e-5*n+1e-6
        rho = max(rho, dv(sa, a, b, A[:, 2], np.sort(sa)[np.linspace(0, len(sa)-1, min(500, len(sa))).astype(int)]))
    # real numbers
    items.sort(key=lambda t: (t[0], t[1])); assert len(items) == n1; delta = hubdev+34*ncl+rho+1; cnt = [0, 0]; worst = 0
    for y, _, e, v in items:
        num[v] = s0+cnt[0] if e == 0 else n-1-cnt[1]; worst = max(worst, abs(cnt[0]-y/2), abs(cnt[1]-y/2)); cnt[e] += 1
    mx("numbers used per end against plan / delta", worst/delta)
    if not opt.get('nofill'): assert worst <= delta+TINY, (worst, delta)
    assert sorted(num.values()) == list(range(n)); ln = sorted(abs(num[a]-num[b]) for a in range(n) for b in adj[a] if a < b)
    err = max(abs(q-i-1) for i, q in enumerate(ln)); extra = sum(1 for a in range(n) for b in adj[a] if a < b)-sum(1+len(h[2])+sum(len(q[1]) for q in h[2]) for h in hubs_info)
    assert extra == u0-1, "given up"
    bound = 2*u0+2*len(W)+e12+Dkid+2*rho+8*delta+10
    if not opt.get('nofill'): assert err <= bound, (err, bound)
    mx("error / bound", err/bound); mx("error", err)
    return dict(n=n, err=err, R=R, W=len(W), groups=[len(p[0]) for p in good], rho=round(rho, 1), bound=round(bound), num=num)

def split(adj, U):
    """hubs for a set U; None if some component has no contact within 2 of all its nodes"""
    Us = set(U); seen = set(U); out = []
    for v in range(len(adj)):
        if v in seen: continue
        comp = [v]; seen.add(v)
        for a in comp:
            for b in adj[a]:
                if b not in seen: seen.add(b); comp.append(b)
        for h in comp:
            con = [b for b in adj[h] if b in Us]
            if not con: continue
            ks = [b for b in adj[h] if b not in Us]; lv = [[q for q in adj[k] if q != h and q not in Us] for k in ks]
            if 1+len(ks)+sum(map(len, lv)) == len(comp): out.append((h, con[0], list(zip(ks, lv)))); break
        else: return None
    return out
def tree3(loads, extra=0, rng=random):
    """root 0, hubs with leaf counts; `extra` more nodes of U, each joined to a random leaf, kid or hub"""
    adj = [[]]; 
    def new(p): adj.append([p]); adj[p].append(len(adj)-1); return len(adj)-1
    for h in loads:
        a = new(0)
        for w in h:
            k = new(a)
            for _ in range(w): new(k)
    return adj
