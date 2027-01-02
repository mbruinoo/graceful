#!/usr/bin/env python3
"""The width W(t) of notes/zero_few_leaves.md, sections 3 and 4, from its definition, on trees with a named inner node v.
Scaled down: L = 40, f = 200, Lambda = f^2/10^4, P0 = 10 f^2. Places are real numbers (spacing and side are not tested here)."""
import random, sys, bisect
rnd = random.Random(3); L, f = 40, 200; f2 = f*f; Lam = f2/10**4; P0 = 10*f2; LONG = 7*f2
def tree(kind, n):
    """principal tree as parent list + stretch lengths; node names 0..n-1"""
    par = [None]
    for i in range(1, n):
        par.append({'random': lambda: rnd.randrange(i), 'caterpillar': lambda: i-1 if i % 2 else max(i-2, 0),
                    'binary': lambda: (i-1)//2, 'star': lambda: 0, 'deep': lambda: max(0, i-rnd.randint(1, 3)),
                    'twostars': lambda: 0 if i < n//20+2 else 1}[kind]())
    return par
def node_tree(par, nlong, where):
    """adjacency of the full tree; a few stretches long. where = list of long ones (child names) or None"""
    n = len(par); G = {i: [] for i in range(n)}; c = n
    long_ = set(where) if where else set(rnd.sample(range(1, n), min(nlong, n-1)))
    for i in range(1, n):
        ln = LONG if i in long_ else rnd.choice((1, 1, 1, 2, 3, 7)); a = par[i]
        for _ in range(ln-1): G[c] = [a]; G[a].append(c); a = c; c += 1
        G[a].append(i); G[i].append(a)
    return G
def order(G, v):
    P = {v: None}; O = [v]
    for a in O:
        for b in G[a]:
            if b != P[a]: P[b] = a; O.append(b)
    return P, O
def place(G, v):
    P, O = order(G, v); ch = {a: [b for b in G[a] if b != P[a]] for a in O}
    deep = {}
    for a in reversed(O): deep[a] = 1 + max((deep[b] for b in ch[a]), default=-1)
    pos = {}; E = []
    def put(a, x): pos[a] = x; E.append((a, P[a])) if P[a] is not None else None
    good = {a: sum(deep[b] >= 3*L*L+4*f for b in ch[a]) >= 2 for a in O}     # two deep arms
    d = {v: 0}; x = None; q = [v]
    for a in q:
        if good[a]: x = a; break
        q += ch[a]
        for b in ch[a]: d[b] = d[a]+1
    def down(a): return max(ch[a], key=lambda b: deep[b])
    def climb(a, h):                                    # steps of f2/L up to P0, along the deepest way
        while h < P0:
            b = down(a) if ch[a] else None
            if b is None: return
            h = h + f2/L; put(b, h); a = b
    if x is not None and d[x] <= 6*f2:
        kind = 'A'; w = [x]
        while w[-1] != v: w.append(P[w[-1]])
        for i, a in enumerate(reversed(w)): put(a, i/2)
        p = d[x]/2
        arms = sorted(ch[x], key=lambda b: -deep[b])[:2]
        for s, b in enumerate(arms):
            a = b; r = 1; put(a, p + s)
            while r < f:                                 # two edges in each round of squares
                for h in (r*r + r, (r+1)**2 - r):
                    a = down(a); put(a, p + h)
                r += 1
            climb(a, p + f2)
    else:
        kind = 'B'; z = 6*f2; put(v, 0); a = v; b = down(v); u = [c for c in ch[v] if c != b][0]
        for i in range(1, z+1): a = down(a); put(a, i/2)
        p = z/2; a = down(a); put(a, p + 2*f2 + 2); climb(a, p + 2*f2 + 2); put(u, z)
    # the rest: stretches hanging on placed nodes
    todo = [a for a in O if a in pos]; queue = [(a, 0) for a in todo]; i = j = 0; hang = []
    qi = 0; cnt = 0
    while qi < len(queue):
        a, ia = queue[qi]; qi += 1
        for b in ch[a]:
            if b in pos: continue
            s = [b]
            while len(ch[s[-1]]) == 1: s.append(ch[s[-1]][0])
            e = s[-1]; cnt += 1
            if ch[e]: i += 1; q_ = 2*Lam*i; queue.append((e, i))
            else: j += 1; q_ = Lam*(2*ia + 2*j + 1)
            hang.append((a, s, q_))
    mo = cnt + 2; T1 = 32*Lam*mo; T = P0 + T1
    for a, s, q_ in hang:
        put_e = s[-1]; pos[put_e] = P0 + q_
        I = lambda j_: P0 + q_*(1 + (j_ + rnd.random()/2)/L)
        k = len(s) - 1
        if k <= 3*L*L:
            for x_, b in zip(sorted(I(0) for _ in range(k)), s): pos[b] = x_
            E.extend((b, P[b]) for b in s)
        else:
            steps = [j_ for j_ in range(L*L+1) if q_*(1 + (j_+.5)/L) < T1]
            for j_, b in zip(steps, s): pos[b] = I(j_)
            for j_, b in zip(steps, reversed(s[:-1])): pos[b] = I(j_)
            lo, hi = s[len(steps)], s[-2-len(steps)]
            pos[lo] = pos[hi] = T*1.01
            E.extend((b, P[b]) for b in s[:len(steps)+1]); E.extend((b, P[b]) for b in s[len(s)-1-len(steps):])
    return kind, pos, E, T, p
def width(pos, E, ts):
    xs = sorted(pos.values()); zs = sorted(pos[a] + pos[b] for a, b in E)
    def plus(v):
        ac = [0]
        for a in v: ac.append(ac[-1] + a)
        return lambda t: (lambda k: k*t - ac[k])(bisect.bisect_left(v, t))
    X, Z = plus(xs), plus(zs)
    return [t - 2*X(t) + Z(2*t) for t in ts]
if __name__ == '__main__':
    seen = {'A': 0, 'B': 0}; lo1 = lo2 = 9e9; hi = 0; runs = 0
    for kind in ('random', 'caterpillar', 'binary', 'star', 'deep', 'twostars'):
        for n in (5, 60, 20000):
            for nl in (1, 3):
                G = node_tree(tree(kind, n), nl, [1] if kind == 'twostars' else None)
                inner = [a for a in G if len(G[a]) >= 2]; near = [a for a in inner if any(len(G[b]) == 1 for b in G[a])]
                for v in (rnd.choice(inner), rnd.choice(near)):
                    k, pos, E, T, p = place(G, v); seen[k] += 1; runs += 1
                    a0 = p + f2
                    ts = [a0 + (P0 - a0)*i/60 for i in range(61)] + [P0 + (T-P0)*i/200 for i in range(1, 200)]
                    W = width(pos, E, ts)
                    a = min(w/f2 for t, w in zip(ts, W)); b = min(w*Lam/(t-P0)**2 for t, w in zip(ts, W) if t-P0 > 1000*Lam) if T-P0 > 2000*Lam else 9e9
                    hi = max(hi, max(w/(100*f2 + 3*(t*t)/Lam) for t, w in zip(ts, W)))
                    if a < .4: print('LOW', kind, n, nl, k, 'deg v', len(G[v]), round(a, 3), 'at t/f2', round(ts[W.index(min(W))]/f2, 2))
                    lo1 = min(lo1, a); lo2 = min(lo2, b)
    print('%d trees with a named inner node: start A %d, start B %d' % (runs, seen['A'], seen['B']))
    print('least W/f^2 = %.2f (claimed: at least 1/2); least W*Lambda/tau^2 for tau > 1000 Lambda = %.1e (claimed: 10^-7); upper bound used up to %.2f' % (lo1, lo2, hi))
