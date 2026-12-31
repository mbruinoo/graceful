#!/usr/bin/env python3
"""Referee A: written from the text of src/blurred/EVERY_TREE.md only.
usage: refA.py NMAX  (families at n=10^3..NMAX)  |  refA.py small  |  refA.py controls"""
import sys, random, math, heapq
from math import isqrt

def hof(n):                       # smallest h with 9h^2 >= n
    h = max(1, isqrt(n)//3)
    while 9*h*h < n: h += 1
    return h

# ---------- the construction ----------
def build(n, E, h=None, root=0, rng=None, mirror=True, order='greedy'):
    h = h or hof(n)
    adj = [[] for _ in range(n)]
    for a, b in E: adj[a].append(b); adj[b].append(a)
    par = [-1]*n; par[root] = root; seq = [root]
    for v in seq:
        for w in adj[v]:
            if w != par[v]: par[w] = v; seq.append(w)
    assert len(seq) == n
    size = [1]*n; inS = [False]*n
    for v in reversed(seq):
        if size[v] > h: inS[v] = True
        elif v != root: size[par[v]] += size[v]
    S = [v for v in seq if inS[v]]; sig = len(S)
    piece = [-1]*n; col = [0]*n; pieces = []
    for v in seq:                              # components of T-S
        if inS[v] or piece[v] >= 0: continue
        i = len(pieces); piece[v] = i; mem = [v]
        for x in mem:
            for w in adj[x]:
                if not inS[w] and piece[w] < 0:
                    piece[w] = i; col[w] = col[x] ^ 1; mem.append(w)
        pieces.append(mem)
    k = len(pieces); assert k and sig
    chosen = []; P = []; Q = []
    for mem in pieces:
        cand = [(x, w) for x in mem for w in adj[x] if inS[w]]
        r, s = rng.choice(cand) if rng else cand[0]
        chosen.append((r, s))
        p = sum(1 for x in mem if col[x] == col[r]); P.append(p); Q.append(len(mem)-p)
    M = sum(map(len, pieces)); assert M == n - sig
    assert max(map(len, pieces)) <= h and sig*(h+1) <= n and sig + M == n
    # order: group by type, greedy on the integer drift (scaled by k)
    types = {}
    for i in range(k): types.setdefault((P[i], Q[i]), []).append(i)
    sp, sq = sum(P), sum(Q); o = []; dp = dq = 0; drift = 0
    if order == 'greedy':
        for _ in range(k):
            best = None
            for (p, q), l in types.items():
                v = max(abs(dp+p*k-sp), abs(dq+q*k-sq))
                if rng:                        # any choice that stays admissible
                    v = (0, rng.random()) if v <= h*k else (1, v)
                if best is None or v < best[0]: best = (v, (p, q))
            t = best[1]; i = types[t].pop()
            if not types[t]: del types[t]
            o.append(i); dp += P[i]*k-sp; dq += Q[i]*k-sq
            drift = max(drift, abs(dp), abs(dq))
    elif callable(order):
        o = order([(P[i]*k-sp, Q[i]*k-sq) for i in range(k)])
        assert sorted(o) == list(range(k))
        for i in o:
            dp += P[i]*k-sp; dq += Q[i]*k-sq; drift = max(drift, abs(dp), abs(dq))
    else:                                      # control: sorted by type
        o = sorted(range(k), key=lambda i: (P[i]-Q[i]))
        for i in o:
            dp += P[i]*k-sp; dq += Q[i]*k-sq; drift = max(drift, abs(dp), abs(dq))
    pos = [-1]*n
    for j, v in enumerate(S): pos[v] = j
    blocks = [[] for _ in range(k)]
    for idx, i in enumerate(o):
        r = chosen[i][0]
        for x in pieces[i]:
            same = col[x] == col[r]
            blocks[idx if (same or not mirror) else k-1-idx].append(x)
    c = sig; starts = [0]
    for b in blocks:
        for x in b: pos[x] = c; c += 1
        starts.append(c - sig)
    return dict(h=h, sig=sig, k=k, M=M, pos=pos, o=o, chosen=chosen, piece=piece, starts=starts,
                drift=drift/k, blocks=blocks)

# ---------- verification from the definition ----------
def measure(n, E, pos):
    assert sorted(pos) == list(range(n)), 'not one-to-one onto 0..n-1'
    L = sorted(abs(pos[a]-pos[b]) for a, b in E)
    return max((abs(l-(i+1)) for i, l in enumerate(L)), default=0), L

def check(n, E, strict=True, **kw):
    R = build(n, E, **kw); h, sig, k, M, pos = R['h'], R['sig'], R['k'], R['M'], R['pos']
    err, L = measure(n, E, pos)
    cnt = [0]*(n+1)
    for l in L: cnt[l] += 1
    c = 0; emax = 0
    for t in range(n):
        c += cnt[t]; emax = max(emax, abs(t-c))
    assert emax == err or emax >= err, (emax, err)
    fails = []
    if R['drift'] > 2*h + 1e-9: fails.append(('drift', R['drift'], 2*h))
    bound = 22*h + 3*sig
    if emax > bound: fails.append(('e', emax, bound))
    if err > bound: fails.append(('kth', err, bound))
    if h == hof(n) and bound > 17*math.sqrt(n)+22: fails.append(('17rootn', bound))
    if R['drift'] <= 2*h:
        m = M/k
        for j, s in enumerate(R['starts']):
            if abs(s-j*m) > 4*h+1e-6: fails.append(('B_j', j, s, j*m)); break
        if max(map(len, R['blocks'])) > 2*h: fails.append(('blocksize',))
        where = [0]*k
        for idx, i in enumerate(R['o']): where[i] = idx+1
        ch = {(min(a, b), max(a, b)) for a, b in R['chosen']}
        n1 = n2 = n3 = 0; l1 = []; l2 = []
        for a, b in E:
            l = abs(pos[a]-pos[b]); pa, pb = R['piece'][a], R['piece'][b]
            if pa >= 0 and pa == pb:
                n1 += 1; l1.append(l)
                if abs(l - m*abs(k+1-2*where[pa])) > 9*h+1e-6: fails.append(('kind1', l, where[pa])); break
            elif (min(a, b), max(a, b)) in ch:
                n2 += 1; l2.append(l); i = where[pa if pa >= 0 else pb]
                if not (i-1)*m-4*h-1e-6 <= l <= i*m+4*h+sig+1e-6: fails.append(('kind2', l, i)); break
            else: n3 += 1; assert pa < 0 or pb < 0
        if (n1, n2, n3) != (M-k, k, sig-1): fails.append(('counts', n1, n2, n3))
        l1.sort(); l2.sort(); i1 = i2 = 0; w1 = w2 = 0
        for t in range(n):
            while i1 < len(l1) and l1[i1] <= t: i1 += 1
            while i2 < len(l2) and l2[i2] <= t: i2 += 1
            w1 = max(w1, abs(i1 - t*(m-1)/m)); w2 = max(w2, abs(i2 - t/m))
        if w1 > 18*h+sig+1e-6: fails.append(('count1', w1, 18*h+sig))
        if w2 > 4*h+sig+1+1e-6: fails.append(('count2', w2, 4*h+sig+1))
    R.update(err=err, emax=emax, bound=bound, fails=fails)
    return R

# ---------- trees ----------
def path(n, r): return [(i, i+1) for i in range(n-1)]
def star(n, r): return [(0, i) for i in range(1, n)]
def doublestar(n, r): return [(0, 1)] + [(i & 1, i) for i in range(2, n)]
def spider(leg):
    def f(n, r):
        E = []; v = 1
        while v < n:
            L = leg(n, r); prev = 0
            for _ in range(min(L, n-v)): E.append((prev, v)); prev = v; v += 1
        return E
    return f
def broom(n, r): a = n//2; return [(i, i+1) for i in range(a)] + [(a, i) for i in range(a+1, n)]
def dbroom(n, r):
    a = n//3; b = 2*n//3
    return [(i, i+1) for i in range(b-1)] + [(0 if i < b+(n-b)//2 else b-1, i) for i in range(b, n)]
def caterpillar(sp, skew=False):
    def f(n, r):
        s = max(2, sp(n)); E = [(i, i+1) for i in range(s-1)]
        for i in range(s, n): E.append((int(s*r.random()**(3 if skew else 1)), i))
        return E
    return f
def recursive(n, r): return [(r.randrange(i), i) for i in range(1, n)]
def pref(n, r):
    ends = [0]; E = []
    for i in range(1, n):
        p = r.choice(ends); E.append((p, i)); ends += [p, i]
    return E
def uniform(n, r):
    s = [r.randrange(n) for _ in range(n-2)]; deg = [1]*n
    for x in s: deg[x] += 1
    q = [i for i in range(n) if deg[i] == 1]; heapq.heapify(q); E = []
    for x in s:
        E.append((heapq.heappop(q), x)); deg[x] -= 1
        if deg[x] == 1: heapq.heappush(q, x)
    E.append((heapq.heappop(q), heapq.heappop(q))); return E
def kary(d):
    def f(n, r): dd = d(n) if callable(d) else d; return [((i-1)//dd, i) for i in range(1, n)]
    return f
def pieces_under(kind):
    """centre with many branches of size <= h: stars hung by a leaf or by the centre, paths"""
    def f(n, r):
        h = hof(n); E = []; v = 1
        while v < n:
            s = min(n-v, h if kind != 'rand' else r.randint(1, h)); ids = list(range(v, v+s)); v += s
            t = r.randrange(3)
            if kind == 'twoclass': t = 0 if len(E) < n//2 else 1
            E.append((0, ids[0]))
            if t == 0:                      # colours (1, s-1): star at its centre
                E += [(ids[0], x) for x in ids[1:]]
            elif t == 1 and s > 1:          # colours (s-1, 1): star hung by a leaf
                E.append((ids[0], ids[1])); E += [(ids[1], x) for x in ids[2:]]
            else: E += list(zip(ids, ids[1:]))
        return E
    return f
FAM = {
 'path': path, 'star': star, 'doublestar': doublestar,
 'spider2': spider(lambda n, r: 2), 'spider3': spider(lambda n, r: 3),
 'spider_rootn': spider(lambda n, r: isqrt(n)), 'spider_h1': spider(lambda n, r: hof(n)+1),
 'spider_h': spider(lambda n, r: hof(n)), 'spider_mixed': spider(lambda n, r: r.randint(1, 3*hof(n))),
 'broom': broom, 'doublebroom': dbroom,
 'cat_rootn': caterpillar(isqrt), 'cat_half': caterpillar(lambda n: n//2), 'cat_skew': caterpillar(lambda n: n//10, True),
 'recursive': recursive, 'pref': pref, 'uniform': uniform,
 'kary2': kary(2), 'kary3': kary(3), 'kary10': kary(10), 'kary_rootn': kary(isqrt), 'kary_h': kary(hof),
 'br_mix': pieces_under('mix'), 'br_rand': pieces_under('rand'), 'br_twoclass': pieces_under('twoclass'),
}

def one(job):
    name, n, variant = job
    r = random.Random(hash((n, variant)) & 0xffff)
    E = FAM[name](n, r)
    perm = list(range(n)); r.shuffle(perm); E = [(perm[a], perm[b]) for a, b in E]
    kw = dict(root=perm[0] if variant == 0 else r.randrange(n), rng=None if variant == 0 else r)
    R = check(n, E, **kw)
    return (name, n, variant, R['h'], R['sig'], R['k'], R['err'], R['emax'], R['bound'], R['drift']/R['h'], R['fails'])

def small():
    r = random.Random(7); bad = []; N = 0; worst = 0
    for it in range(60000):
        n = r.randint(2, 60)
        f = r.choice([recursive, uniform, pref, path, star, doublestar, broom, FAM['spider2'], FAM['br_mix'], FAM['cat_half']])
        if f is uniform and n < 3: continue
        E = f(n, r); h = r.choice([hof(n), 1, 2, 3, 5, 8])
        if n <= h: continue
        R = check(n, E, h=h, root=r.randrange(n), rng=r if it & 1 else None); N += 1
        worst = max(worst, R['err']/R['bound'])
        if R['fails']: bad.append((n, h, E, R['fails']))
    print('small: trees', N, 'failures', len(bad), 'max err/(22h+3sigma)', round(worst, 3))
    if bad: print(min(bad, key=lambda x: x[0]))

def controls():
    n = 100000; r = random.Random(1)
    for name in ('spider2', 'br_twoclass', 'path', 'recursive'):
        E = FAM[name](n, r)
        for lab, kw in (('construction', {}), ('no mirror', dict(mirror=False)), ('sorted order', dict(order='sorted'))):
            R = check(n, E, **kw)
            print(f'control {name:12s} {lab:13s} err={R["err"]:6d} bound={R["bound"]} drift/h={R["drift"]/R["h"]:.1f} fails={[f[0] for f in R["fails"]]}')
    E = path(100, r); R = build(100, E); p = R['pos'][:]; p[0] = p[1]
    try: measure(100, E, p); print('collision control FAILED')
    except AssertionError as e: print('collision control caught:', e)

if __name__ == '__main__':
    a = sys.argv[1]
    if a == 'small': small()
    elif a == 'controls': controls()
    else:
        from multiprocessing import Pool
        ns = [x for x in (336, 1000, 10000, 100000, 1000000) if x <= int(a)]
        jobs = [(f, n, v) for n in ns for f in FAM for v in (0, 1) if not (n >= 1000000 and v)]
        nbad = 0; top = {}
        with Pool(4) as p:
            for res in p.imap(one, jobs):
                name, n, v, h, sig, k, err, emax, bound, dr, fails = res
                if fails: nbad += 1; print('FAIL', res)
                top[n] = max(top.get(n, (0, '')), (err/math.sqrt(n), name))
                if n >= 100000 and v == 0:
                    print(f'{name:13s} n={n} h={h} sigma={sig} k={k} err={err} bound={bound} drift/h={dr:.2f}', flush=True)
        print('trees', len(jobs), 'failures', nbad)
        for n in top: print('n', n, 'largest err/sqrt n %.2f' % top[n][0], top[n][1])
