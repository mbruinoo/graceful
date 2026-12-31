"""Even branches (EVEN_BRANCHES.md): spine first-come, every light branch hung steadily over the rest of the filling.
python3 even.py check   the theorem with its own signs (Beck-Fiala), small trees, every bound of the proof asserted
python3 even.py big [million]   random tags in place of the signs, large trees, against the 4 sqrt n construction
A tree is a parent list, par[0] = -1, par[v] < v."""
import math, os, random, sys
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../notes/proofs/check_every_B"))
import fill as B

def parts(par, h):
    """spine order (depth-first, small subtrees first), its colours, light branches [(spine index, contact colour nodes in order..)]"""
    n = len(par); size = [1]*n; ch = [[] for _ in range(n)]; dep = [0]*n
    for v in range(n-1, 0, -1): size[par[v]] += size[v]
    for v in range(1, n): ch[par[v]].append(v); dep[v] = dep[par[v]]+1
    spine = []; lights = []; st = [0]; d = 0
    while st:
        v = st.pop(); i = len(spine); spine.append(v)
        hv = sorted((c for c in ch[v] if size[c] >= h), key=lambda c: -size[c]); d = max(d, len(hv)); st += hv
        for c in ch[v]:
            if size[c] < h:
                br = [c]
                for x in br: br += ch[x]
                a = sum((dep[x]-dep[c]) % 2 == 0 for x in br)
                lights.append((i, br, a, len(br)-a))
    return spine, lights, dep, d

def fluid(n, spine, lights, dep):
    """times s_i, and pi, P on the pieces between them"""
    s = len(spine); m = [0]*s; A = [0]*s; Bb = [0]*s
    for i, br, a, b in lights: m[i] += len(br); A[i] += a; Bb[i] += b
    un = sum(m); y = 0.0; P = 0.0; S = []; PI = []; PP = []; ra = rb = 0.0
    for i in range(s):
        S.append(y); PP.append(P); un -= m[i]
        ra += A[i]/(n-y); rb += Bb[i]/(n-y)
        v = (s-i+un)/(n-y)                     # speed of the spine = 1 - rho
        if i == s-1: v1 = v if v > 1e-12 else 1
        sl = v if dep[spine[i]] % 2 == 0 else 0.0
        den = v+2*rb; PI.append(min(1.0, (sl+rb)/den))
        step = 1/v; P += PI[-1]*step; y += step
    S.append(y); PP.append(P)                  # spine finished at y = n (up to rounding); rho < 1 until then
    if n-y > 1e-9: PI.append(.5 if rb < 1e-12 else rb/(2*rb))
    else: PI.append(.5)
    S.append(float(n)); PP.append(P+PI[-1]*max(0, n-y))
    return S, PI, PP

def place(par, spine, lights, dep, S, tag, side):
    n = len(par); x = [0]*n; L = 0; R = n-1
    it = [(S[i], 0, i) for i in range(len(spine))] + [(tag[b], 1, b) for b in range(len(lights))]
    it.sort(); seq = []
    for _, k, i in it:
        if k == 0:
            v = spine[i]; seq.append(v)
            if dep[v] % 2 == 0: x[v] = L; L += 1
            else: x[v] = R; R -= 1
        else:
            br = lights[i][1]; seq += br; c = dep[br[0]] + (0 if side[i] else 1)
            for v in br:
                if (dep[v]-c) % 2 == 0: x[v] = L; L += 1
                else: x[v] = R; R -= 1
    assert L == R+1
    run.time = np.empty(n); run.time[seq] = np.arange(n)
    return x

def random_tags(n, spine, lights, S, PI, rnd):
    groups = {}
    for b, (i, br, _, _) in enumerate(lights): groups.setdefault((i, len(br).bit_length()), []).append(b)
    tag = [0.0]*len(lights)
    for (i, _), g in groups.items():
        rnd.shuffle(g); w = (n-S[i])/len(g); th = rnd.random()
        for r, b in enumerate(g): tag[b] = min(n-1e-9, S[i]+(r+th)*w)
    order = sorted(range(len(lights)), key=lambda b: tag[b]); side = [False]*len(lights); acc = {}; j = 0
    for b in order:
        while S[j+1] <= tag[b] and j+1 < len(PI): j += 1
        k = (lights[b][0], len(lights[b][1]).bit_length()); a = acc.get(k, rnd.random())+PI[j]
        side[b] = a >= 1; acc[k] = a-(a >= 1)
    return tag, side

# ---------- the proof's own signs ----------
def beck_fiala(V, x, bound, tight=False):
    """V: rows x columns, column l1 <= bound; x in [0,1]; returns 0/1 with every row sum moved by at most bound"""
    x = x.copy(); x0 = x.copy(); eps = 1e-9; aV = abs(V)
    assert (aV.sum(0) <= bound+1e-6).all()
    while True:
        fl = np.where((x > eps) & (x < 1-eps))[0]
        if len(fl) == 0: break
        w = aV[:, fl].sum(1); act = np.where(w > bound)[0]; assert len(act) < len(fl)
        if tight: act = np.argsort(-w)[:len(fl)-1]                        # keep as many rows fixed as possible, heaviest first
        if len(act):
            u, s, vt = np.linalg.svd(V[np.ix_(act, fl)], full_matrices=True); z = vt[-1]
        else: z = np.zeros(len(fl)); z[0] = 1
        with np.errstate(divide="ignore"):
            t = np.where(z > 1e-12, (1-x[fl])/np.where(abs(z) > 1e-12, z, 1), np.where(z < -1e-12, -x[fl]/np.where(abs(z) > 1e-12, z, 1), np.inf)).min()
        x[fl] += t*z
        x[abs(x) < 1e-8] = 0; x[abs(x-1) < 1e-8] = 1
    x = np.round(x); assert tight or (abs(V@(x-x0)) <= bound+1e-5).all()
    return x

def signed_tags(n, spine, lights, S, PI, PP, tight=False):
    M = max(1, math.ceil(math.log2(n))); N = 2**M; m = len(lights); s = len(spine)
    Sx = np.array(S); PPx = np.array(PP); 
    P = lambda y: np.interp(y, Sx, PPx)
    cl = [len(l[1]).bit_length()-1 for l in lights]; J = max(cl)+1
    nf = 2*J+2                                       # mass and L-nodes per class, contact time, contact length
    def cum(b, lo, hi, sd):
        """cumulative functions on 0..N of the law: tag uniform on (lo,hi), side by pi (sd None) or fixed; unnormalised by 1/(hi-lo)"""
        i, br, a, bb = lights[b]; u = np.arange(N+1.0); si = S[i]; w = hi-lo
        clip = lambda y: np.clip(y, lo, hi)
        PL = lambda y: P(clip(y))-P(lo); PR = lambda y: clip(y)-lo-PL(y)          # measure of L / R up to y
        tL, tR = PL(hi), PR(hi)
        fL = fR = 1/w
        if sd is not None: fL = 1/tL if sd else 0; fR = 0 if sd else 1/tR
        out = np.zeros((nf, N+1)); c = cl[b]; z = 2.0**(c+1)
        out[c] = (a+bb)/z*(fL*PL(u)+fR*PR(u)); out[J+c] = (a*fL*PL(u)+bb*fR*PR(u))/z
        out[2*J] = fL*PL(u)+fR*PR(u)
        # lengths: same end grows from 0, other end falls from n-s; hub on L: L-contact P(y)-P(s), R-contact n-P(s)-Q(y); hub on R mirrored
        Q = lambda y: y-P(y); hubL = dep_[spine[i]] % 2 == 0
        F, G = (P, Q) if hubL else (Q, P); f1, f2 = (fL, fR) if hubL else (fR, fL)
        same = np.clip(u, F(lo)-F(si), F(hi)-F(si))-(F(lo)-F(si))
        top, bot = n-F(si)-G(lo), n-F(si)-G(hi)
        other = np.clip(u, bot, top)-bot
        out[2*J+1] = f1*same+f2*other
        return out
    dep_ = signed_tags.dep
    lo = np.array([S[l[0]] for l in lights]); hi = np.full(m, float(n)); fl0 = sum(cum(b, lo[b], hi[b], None) for b in range(m)); cur = fl0
    bound = 8.0*(M+1); worst = 0
    def dyad(c):                                      # cumulative -> all dyadic interval sums
        return np.concatenate([np.diff(c[:, ::2**k], axis=1).ravel() for k in range(M+1)])
    for r in range(M+1):
        opt = []
        for b in range(m):
            if r < M: mid = (lo[b]+hi[b])/2; o = [(lo[b], mid, None), (mid, hi[b], None)]; p = .5
            else: p = min(1, max(0, (P(hi[b])-P(lo[b]))/(hi[b]-lo[b]))); p = 0 if p < 1e-9 else 1 if p > 1-1e-9 else p; o = [(lo[b], hi[b], True), (lo[b], hi[b], False)]
            opt.append((o, p))
        V = []; 
        for b, (o, p) in enumerate(opt):
            if p in (0, 1): V.append(np.zeros(nf*(2**(M+1)-1))); continue
            V.append(dyad(cum(b, *o[0])-cum(b, *o[1])))
        V = np.array(V).T; keep = abs(V).sum(1) > 0
        e = beck_fiala(V[keep], np.array([p for _, p in opt]), bound, tight)
        ch = [o[0] if e[b] else o[1] for b, (o, _) in enumerate(opt)]
        lo = np.array([c[0] for c in ch]); hi = np.array([c[1] for c in ch])
        cur = sum(cum(b, *ch[b]) for b in range(m)); worst = max(worst, abs(cur-fl0).max())
        assert tight or abs(cur-fl0).max() <= 8*(M+1)**2*(r+1)+1e-4
    assert (hi-lo <= 1+1e-9).all()
    # the calculation at the centre of the proof: each hub's contact lengths are spread evenly over [0, n - s_v]
    for u in range(N+1):
        want = sum(min(1, u/(n-S[l[0]])) for l in lights); assert abs(fl0[2*J+1][u]-want) < 1e-6*m
        assert abs(fl0[2*J][u] - sum(min(1, max(0, u-S[l[0]])/(n-S[l[0]])) for l in lights)) < 1e-6*m
    # evenness of the fluid: every functional grows at most at rate 1 in total
    assert np.diff(fl0[2*J+1]).max() <= 1+1e-6 and np.diff(fl0[2*J]).max() <= 1+1e-6
    return list(lo), [c[2] for c in ch], worst, M

def chain(par, h, x, spine, lights, dep, S, d, lo, hi):
    """section 3 with measured deviations: |e| <= cut + h + (contact lengths off) + (contact times off) + 2"""
    n = len(par); m = np.array([S[i] for i, *_ in lights]); 
    if len(m) == 0: assert max(-lo, hi) <= d*math.log2(n)+h+2; return
    X = np.array(x)
    c = np.array([l[1][0] for l in lights]); hub = np.array([spine[l[0]] for l in lights])
    C = np.zeros(n+2); w = n-m; u, cn = np.unique(w, return_counts=True); t = np.arange(n+1.0)
    # C(t) = sum (1 - t/w)^+ : piecewise linear, summed through sorted w
    cc = np.concatenate([np.cumsum(cn[::-1])[::-1], [0]]); ci = np.concatenate([np.cumsum((cn/u)[::-1])[::-1], [0]])
    j = np.searchsorted(u, t, side="right"); C = cc[j]-t*ci[j]
    ln = np.sort(abs(X[c]-X[hub])); longer = len(c)-np.searchsorted(ln, t, side="right")
    tm = np.sort(run.time[c]); before = np.searchsorted(tm, t, side="left")
    d2 = abs(longer-C).max(); d3 = abs(before-C[::-1]).max(); run.dev = (d2, d3)
    assert max(-lo, hi) <= d*math.log2(n)+h+d2+d3+2, (lo, hi, d2, d3)

def run(par, h, how, rnd):
    n = len(par); spine, lights, dep, d = parts(par, h); S, PI, PP = fluid(n, spine, lights, dep)
    assert abs(PP[-1]-n) > -1 and S[-2] <= n+1e-6
    if not lights: tag, side, w, M = [], [], 0, 0
    elif how != "random": signed_tags.dep = dep; tag, side, w, M = signed_tags(n, spine, lights, S, PI, PP, how == "tight")
    else: (tag, side), w, M = random_tags(n, spine, lights, S, PI, rnd), 0, 0
    x = place(par, spine, lights, dep, S, tag, side); assert sorted(x) == list(range(n))
    lo, hi = B.errors(par, x)
    chain(par, h, x, spine, lights, dep, S, d, lo, hi)
    if how == "signs": assert max(-lo, hi) <= d*math.log2(n)+176*h*(math.log2(n)+2)**3
    return max(-lo, hi), d, len(spine), len(lights), w

def hubs(n, kind, rnd):
    """trees that need care: hubs with many light branches"""
    q = math.isqrt(n); par = [-1]; tot = lambda: len(par)
    def legs(u, c, g):
        for _ in range(c):
            p = u
            for _ in range(g): par.append(p); p = len(par)-1
    if kind == "path of equal hubs, legs of 2":
        u = 0
        while tot() < n: legs(u, q//2, 2); par.append(u); u = len(par)-1
    elif kind == "path of unequal hubs":
        u = 0
        while tot() < n:
            legs(u, int(q**(2*rnd.random())), rnd.choice([1, 1, 2, 3, 5]))
            for _ in range(rnd.randrange(1, 2*q)): par.append(u); u = len(par)-1
    elif kind == "binary tree of hubs":
        q2 = [0]
        for u in q2:
            if tot() >= n: break
            legs(u, rnd.randrange(1, q), rnd.choice([1, 2, 4]))
            for _ in range(2): par.append(u); q2.append(len(par)-1)
    elif kind == "star of hubs":
        for _ in range(q): par.append(0); legs(len(par)-1, q//2, 2)
    elif kind == "pairs of hubs at one node":
        for _ in range(q//2): par.append(0); a = len(par)-1; legs(a, q//2, 2); par.append(a); legs(len(par)-1, q//2, 2)
    return par

KINDS = ["path of equal hubs, legs of 2", "path of unequal hubs", "binary tree of hubs", "star of hubs", "pairs of hubs at one node"]
def one(job):
    name, par, h = job; r = random.Random(1)
    e, d, s, l, w = run(par, h, "signs", r); e2, *_, w2 = run(par, h, "tight", r)
    return f"n={len(par):4d} {name:30s} h={h} d={d:3d} spine={s:4d} light={l:4d}  largest |e|: {e:3d} with the proof's constants, {e2:3d} with as many sums held as possible (sums off by {w2:.1f})"

def large(job):
    n, k = job; rnd = random.Random(5+k)
    if k == 5: name, par = "random attachment", [-1]+[rnd.randrange(v) for v in range(1, n)]
    elif k == 6:
        name, par, ends = "preferential", [-1, 0], [0, 1]
        for v in range(2, n): p = rnd.choice(ends); par.append(p); ends += [p, v]
    else: name = KINDS[k]; par = hubs(n, name, rnd)
    e, h, d = min((lambda r: (r[0], h, r[1]))(run(par, h, "random", rnd)) for h in ((8, 32, 128) if n >= 10**6 else (3, 8, 16, 32, 64, 128)))
    lo, hi = B.errors(par, B.fill(par, B.best_h(len(par)), check=False)[0])
    return f"n={len(par):8d} {name:30s} largest |e|={e:5d} (h={h}, d={d})   4 sqrt n construction: {max(-lo,hi):5d}   sqrt n={math.isqrt(len(par))}"

if __name__ == "__main__":
    rnd = random.Random(5); mode = sys.argv[1] if len(sys.argv) > 1 else "check"
    if mode == "check":
        from multiprocessing import Pool
        jobs = []
        for n in (6, 12, 25, 50, 90):
            T = [("attach", [-1]+[rnd.randrange(v) for v in range(1, n)]) for _ in range(3)] + [("star", B.star(n)), ("path", B.path(n))] + [(k, hubs(n, k, rnd)) for k in KINDS]
            jobs += [(name, par, h) for name, par in T for h in (2, 3, 6) if h < len(par) <= 260]
        with Pool(3) as p: R = p.map(one, jobs, chunksize=4)
        for r in R: print(r)
        print(f"{len(R)} trees and h: all bounds of the proof hold")
    else:
        from multiprocessing import Pool
        jobs = [(n, k) for n in [10**4, 10**5]+([10**6] if "million" in sys.argv else []) for k in range(7)]
        with Pool(3) as p:
            for r in p.imap(large, jobs): print(r, flush=True)
