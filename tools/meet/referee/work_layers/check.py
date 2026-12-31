"""Referee A's program for LAYERS.md sections 1-3, written from the text.  python3 check.py [control]"""
import sys, random, math
from fractions import Fraction as Fr
from bisect import bisect_left

def gen(rng, big=False):
    """random class tree: list of parents (None = root), class of each node, {path class: nodes in order}"""
    par, cls, mem, paths = [], [], [], {}
    def add(p, c):
        par.append(p); cls.append(c); mem[c].append(len(par)-1); return len(par)-1
    for c in range(rng.randrange(1, 8)):
        kind = rng.choice('PBRRRR') if c else rng.choice('PB1')
        mem.append([])
        if kind == 'R':
            p = rng.randrange(c); m = rng.choice((1, 1, 2, 3, 3, 4, 5, 8, 13 if big else 2))
            if len(mem[p])*m > (3000 if big else 60): m = 1
            for x in list(mem[p]):
                for _ in range(m): add(x, c)
        elif kind == 'P':
            L = rng.choice((1, 2, 3, 4, 5, 8, 100 if big else 9))
            prev = rng.randrange(len(par)) if par else None
            for _ in range(L): prev = add(prev, c)
            paths[c] = list(mem[c])
        elif kind == '1': add(None, c)
        else:
            k = rng.choice((1, 2, 3, 5, 9, 200 if big else 12))
            for _ in range(k):
                add(rng.randrange(len(par)) if par else None, c)
    return par, cls, paths

def build(par, cls, paths, control=None, detail=True, root_rule=True):
    n = len(par); ids = sorted(set(cls)); T = len(ids)
    mem = {c: [v for v in range(n) if cls[v] == c] for c in ids}
    kids = {}
    for v in range(n):
        if par[v] is not None: kids.setdefault((par[v], cls[v]), []).append(v)
    reg = {}
    for o in ids:
        if root_rule and any(par[v] is None for v in mem[o]): continue
        ps = {cls[par[v]] for v in mem[o] if par[v] is not None}
        if len(ps) == 1:
            p = next(iter(ps)); ms = {len(kids.get((x, o), ())) for x in mem[p]}
            if p != o and len(ms) == 1: reg[o] = (p, ms.pop())
    for o in list(reg):               # circle test
        x, seen = o, set()
        while x in reg:
            if x in seen: return None
            seen.add(x); x = reg[x][0]
    P = [c for c in paths if c not in reg]
    B = sum(1 for v in range(n) if cls[v] not in reg and cls[v] not in paths and par[v] is not None)
    low, high, w = {}, {}, {}
    def put(o, seq_lo, seq_hi, odd):
        low[o], high[o] = seq_lo, seq_hi
        if odd is not None: w[o] = odd
    for o in ids:
        if o in reg: continue
        s = paths.get(o, mem[o]); q = len(s)//2
        put(o, s[0:2*q:2], s[1:2*q:2], s[-1] if len(s) % 2 else None)
    while len(low) < T:
        for o, (p, m) in reg.items():
            if o in low or p not in low: continue
            N = len(mem[o])//2; Np = len(low[p]); wp = w.get(p); eps = wp is not None
            assert N == m*Np + eps*(m//2), "numbers fit"
            mu = m//2 if eps else 0
            pool = {x: list(kids[x, o]) for x in mem[p]}
            res = []
            for parents in (low[p], high[p]):
                out, r = [], 0
                for i in range(1, N+1):
                    if mu and i*mu//N > (i-1)*mu//N: x = wp
                    else: x = parents[r//m]; r += 1
                    out.append(pool[x].pop())
                res.append(out)
            left = [v for x in pool for v in pool[x]]
            assert len(left) == (1 if eps and m % 2 else 0) or (not eps and not left)
            put(o, res[1], res[0], left[0] if left else None)   # children of low parents are high
    u = len(w); n1 = n-u
    lab = [None]*n; time = [None]*n
    for i, v in enumerate(w.values()): lab[v] = time[v] = i
    ideal, side, items = {}, {}, []
    for o in ids:
        N = len(low[o])
        for i in range(1, N+1):
            for v, s, t in ((low[o][i-1], 1, Fr((i-1)*n1, N)), (high[o][i-1], 0, Fr(i*n1, N))):
                ideal[v] = t; side[v] = s; items.append((t, s, v))
    if control == 'shuffle':
        rng = random.Random(1); times = [t for t, s, v in items]; rng.shuffle(times)
        items = [(t, s, v) for t, (_, s, v) in zip(times, items)]
    items.sort(key=lambda a: (a[0], a[1]))
    lo, hi = u, n-1
    for k, (t, s, v) in enumerate(items):
        time[v] = u+k
        if s: lab[v] = lo; lo += 1
        else: lab[v] = hi; hi -= 1
    assert sorted(lab) == list(range(n))
    L = sorted(abs(lab[v]-lab[par[v]]) for v in range(n) if par[v] is not None)
    err = max((abs(x-k) for k, x in enumerate(L, 1)), default=0)
    bound = 12*T+B+3*len(P)+2
    info = dict(err=err, bound=bound, T=T, n=n, ratio=0.0, plan=0.0)
    if control: return info
    assert err <= bound, ("THEOREM", err, bound)
    if not detail: return info
    for t, s, v in items:                                     # (1)
        assert abs(time[v]-u-t) <= T, "time"
        if s: assert 0 <= lab[v]-u-t/2 <= T, ("lo", lab[v]-u-t/2)
        else: assert -T <= (n-1-lab[v])-t/2 <= 0, "hi"
    S, G, RS, RT = [], [], [], []
    odd = set(w.values())
    for o, (p, m) in reg.items():
        cs, ct = [], []
        for v in mem[o]:
            if v in odd: continue
            x = par[v]; y = ideal[v]
            if x in odd: sl = y/2 if not side[v] else n1-y/2
            else: assert side[x] != side[v]; sl = (ideal[x]+y)/2
            rs = n-1-abs(lab[v]-lab[x]); assert -T-1 <= rs-sl <= u+T, ("slot shift", rs-sl)
            cs.append(sl); ct.append(y); RS.append(rs); RT.append(time[v])
        cs.sort(); ct.sort(); Np = len(low[p]); mu = m//2 if p in w else 0
        dens = (Fr(2*m*Np, n1) if n1 else 0) + (Fr(2*mu, n1) if n1 else 0)
        for x in pts(cs+ct, n1):
            a = bisect_left(cs, x)-dens*x; b = bisect_left(ct, x)-dens*x
            assert -3 <= a <= 3, ("class slots", a)
            assert -5 <= b <= 4, ("class tags", b)
            info['plan'] = max(info['plan'], abs(a-b))
    RS.sort(); RT.sort()
    for x in range(n+1):
        d = bisect_left(RS, x)-bisect_left(RT, x)
        assert -9*T <= d <= 11*T+1, ("combined", d)
        info['ratio'] = max(info['ratio'], abs(d)/T)
    return info

def pts(a, n1):
    e = Fr(1, 10**9); s = {Fr(0), Fr(n1)}
    for z in a: s.add(z); s.add(z+e)
    return [x for x in s if 0 <= x <= n1]

if __name__ == "__main__":
    rng = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 7)
    import time as tm; t0 = tm.time()
    cnt = 0; worst = [0, 0, 0]
    seen = dict(under_B=0, under_path=0, two_reg=0, m1=0)
    while tm.time()-t0 < 40:
        par, cls, paths = gen(rng)
        if len(par) > 400: continue
        i = build(par, cls, paths); cnt += 1
        worst = [max(worst[0], i['err']/i['T']), max(worst[1], i['ratio']), max(worst[2], i['plan'])]
    print("small random", cnt, "max err/T %.2f, max |slots-tags|/T %.2f, per class plan diff %.2f" % tuple(map(float, worst)))
    cnt = 0; w = 0; nm = 0; t0 = tm.time()
    while tm.time()-t0 < 20:
        par, cls, paths = gen(rng, True)
        if len(par) > 40000: continue
        i = build(par, cls, paths, detail=False); cnt += 1; w = max(w, i['err']/i['T']); nm = max(nm, i['n'])
    print("big random", cnt, "largest n", nm, "max err/T %.2f" % w)
    # controls: a spoiled timetable must break the bound on a large tree
    b = 20; par = [None]+list(range(b-1)); cls = [0]*b
    for c in (1, 2):
        for x in [v for v in range(len(par)) if cls[v] == c-1]:
            for _ in range(b): par.append(x); cls.append(c)
    paths = {0: list(range(b))}
    print("T_20", build(par, cls, paths, detail=False))
    print("control shuffled times", build(par, cls, paths, control='shuffle'))
    # root inside a class that the printed definition calls regular: node 0 = root and nodes 2,3,4 in class 1, node 1 (their parent) alone in class 0
    par = [None, 0, 1, 1, 1]; cls = [1, 0, 1, 1, 1]
    try: print("root-in-regular", build(par, cls, {}, root_rule=False))
    except Exception as e: print("root-in-regular under the printed definition: construction fails:", type(e).__name__, e)
    print("same tree with the root's class not regular", build(par, cls, {}))
