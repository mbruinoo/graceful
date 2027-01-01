# Referee A. Lemmas 1, 2, 5 of few_leaves_B.md built as written, balance checked by direct
# row-by-row bookkeeping (no use of Lemmas 3, 4). Exact integers, huge w.
import random, sys

def gen(rng, maxk=4, maxn=6, pbig=0.6):
    k = rng.randint(1, maxk)
    cl = []
    for c in range(k):
        n = rng.randint(1, maxn)
        shape = rng.choice(['rand', 'path', 'star'])
        par = [None] + [i-1 if shape=='path' else (0 if shape=='star' else rng.randrange(i)) for i in range(1, n)]
        cl.append({'n': n, 'par': par, 'ext': [0]*n})
    def add(c):
        n = cl[c]['n']
        cl[c]['ext'][rng.choice([0, n-1, rng.randrange(n)])] += 1
    for c in range(1, k):
        add(c); add(rng.randrange(c))
    add(rng.randrange(k))
    nodes = []; edges = []
    for ci, c in enumerate(cl):
        base = len(nodes); flip = rng.randrange(2); dep = []
        for i in range(c['n']):
            p = c['par'][i]
            dep.append(0 if p is None else dep[p]+1)
            nodes.append({'c': ci, 'ext': c['ext'][i], 'deg': 0, 'side': (dep[i]+flip) % 2, 'adj': []})
            if p is not None:
                edges.append((base+p, base+i))
                nodes[base+p]['adj'].append(base+i); nodes[base+i]['adj'].append(base+p)
    for v in nodes:
        v['e'] = len(v['adj']) + v['ext'] - 2
        v['big'] = rng.random() < pbig
    assert sum(v['e'] for v in nodes) == -1
    return nodes, edges, k

def excluded(nodes, k):
    # all clusters paths with e != 0 only at ends of T''
    return all(len(v['adj']) <= 2 and v['e'] in (0, -1) for v in nodes) and \
           all(len(v['adj'])+v['ext'] <= 2 for v in nodes)

def rows(rng, nodes, k):
    mem = [[i for i, v in enumerate(nodes) if v['c'] == c] for c in range(k)]
    E = [sum(nodes[i]['e'] for i in m) for m in mem]
    for c in range(k):
        assert E[c] == sum(nodes[i]['ext'] for i in mem[c]) - 2
    f = [None]*len(nodes)
    def bfs(srcs):
        order = list(srcs); par = {s: None for s in srcs}
        for x in order:
            for y in nodes[x]['adj']:
                if y not in par: par[y] = x; order.append(y)
        return order, par
    def path(a, b):
        _, par = bfs([a]); p = [b]
        while p[-1] != a: p.append(par[p[-1]])
        return p[::-1]
    ds = rng.choice([c for c in range(k) if E[c] == -1])
    rho = [None]*len(nodes)
    if max(E) > 0:
        case = 'A'
        for c in range(k):
            order, par = bfs([mem[c][0]])
            s0 = nodes[mem[c][0]]['side']
            for x in order: f[x] = (nodes[x]['side'] - s0) % 2
        # parity a: sum e*side - a even
        a = sum(v['e']*v['side'] for v in nodes) % 2
        big = next(c for c in range(k) if E[c] > 0)
        r = [None]*k
        for c in range(k):
            if c == ds: continue
            need = (nodes[mem[c][0]]['side'] + a - f[mem[c][0]]) % 2
            r[c] = 1 if need else 2
            if c == big: r[c] += 2*len(nodes)
        C = sum(nodes[i]['e']*(f[i]+r[c]) for c in range(k) if c != ds for i in mem[c]) + sum(nodes[i]['e']*f[i] for i in mem[ds])
        r[ds] = C
        for c in range(k):
            for i in mem[c]: rho[i] = f[i] + r[c]
    else:
        case = 'B'
        nD = [0]*k
        branch = None
        for c in range(k):
            ex = [i for i in mem[c] for _ in range(nodes[i]['ext'])]
            if c != ds:
                assert len(ex) == 2
                P = path(*ex)
                vals = {x: j % 2 for j, x in enumerate(P)}
            else:
                assert len(ex) == 1
                br = [i for i in mem[c] if len(nodes[i]['adj'])+nodes[i]['ext'] >= 3]
                if br:
                    branch = rng.choice(br); P = path(branch, ex[0]); case = 'Bb'
                else:
                    ends = [i for i in mem[c] if len(nodes[i]['adj'])+nodes[i]['ext'] == 1]
                    assert len(ends) == 1; P = path(ends[0], ex[0]); case = 'Bp'
                vals = {x: j for j, x in enumerate(P)}
            order, par = bfs(P)
            for x in order:
                if x not in vals: vals[x] = vals[par[x]] - 1; nD[c] += 1
            for x in order: f[x] = vals[x]
        r = [None]*k
        r[ds] = sum(nD)
        a = (r[ds] + f[mem[ds][0]] - nodes[mem[ds][0]]['side']) % 2
        for c in range(k):
            if c == ds: continue
            r[c] = 1 - min(f[i] for i in mem[c])
            if (r[c] + f[mem[c][0]] - nodes[mem[c][0]]['side'] - a) % 2: r[c] += 1
        for c in range(k):
            for i in mem[c]: rho[i] = f[i] + r[c]
    a = (rho[0] - nodes[0]['side']) % 2
    assert min(rho) >= 1, ('row<1', case, rho)
    assert all((rho[i]-nodes[i]['side']) % 2 == a for i in range(len(nodes))), ('parity', case)
    assert all(abs(rho[x]-rho[y]) == 1 for x in range(len(nodes)) for y in nodes[x]['adj'])
    assert sum(v['e']*rho[i] for i, v in enumerate(nodes)) == 0, ('sum', case)
    return rho, case

def small(nodes, edges, rho, paperg=True, rng=None):
    n = len(nodes)
    first = {}
    for i in sorted(range(n), key=lambda i: rho[i]):
        if nodes[i]['big'] and rho[i] not in first: first[rho[i]] = i
    g = [None]*n
    if paperg:
        for s, v in enumerate(nodes):
            if first.get(rho[s]) == s: g[s] = 0
            elif v['big']: g[s] = 5*4**s
            else: g[s] = -5*4**s if v['e'] > 0 else 5*4**s
    else:  # small g found greedily, same conditions
        used = {}
        for s, v in sorted(enumerate(nodes), key=lambda p: first.get(rho[p[0]]) != p[0]):
            if first.get(rho[s]) == s: g[s] = 0; continue
            cand = 1
            while True:
                x = cand if (v['big'] or v['e'] <= 0) else -cand
                ok = all(not (g[t] is not None and rho[t] == rho[s] and (abs(g[t]-x) < (5 if v['big'] and nodes[t]['big'] else 1))) for t in range(n))
                if ok:
                    g[s] = x
                    sums = {}
                    for a, b in edges:
                        if g[a] is None or g[b] is None: continue
                        key = (min(rho[a], rho[b]), g[a]+g[b])
                        if key in sums: ok = False; break
                        sums[key] = 1
                    if ok: break
                    g[s] = None
                cand += 1
    for r in set(rho):
        R = [g[i] for i in range(n) if rho[i] == r]
        assert len(R) == len(set(R))
        B = sorted(g[i] for i in range(n) if rho[i] == r and nodes[i]['big'])
        assert not B or (B[0] == 0 and all(y-x >= 5 for x, y in zip(B, B[1:])))
    sums = [(min(rho[a], rho[b]), g[a]+g[b]) for a, b in edges]
    assert len(sums) == len(set(sums)), 'cluster sums collide'
    M = max(rho)+3
    e = [0]*(M+1)
    for i, v in enumerate(nodes): e[rho[i]] += v['e']
    eps = []; t = 0
    for i in range(M+1): t += e[i]; eps.append(t)
    v = [1+x for x in eps]
    assert sum(v[:M]) == 0
    borders = []  # (row, g_left, h, nu, tau)
    for r in range(M):
        B = sorted(g[i] for i in range(n) if rho[i] == r and nodes[i]['big'])
        for x, y in zip(B, B[1:]): borders.append([r, x, y-x, 2, 0])
    u = [0]*(M+1)
    for r, x, h, nu, tau in borders: u[r] += h
    def G():
        return sum(nodes[i]['e']*g[i] for i in range(n)) + sum(u[r]*(u[r]-1-eps[r]) for r in range(M)) - sum(2*h*x+h*(h-1)//2+h*nu+tau for r, x, h, nu, tau in borders)
    d = [abs(v[i]) for i in range(M)]
    d[0] = 1; d[M-1] = 0
    need = lambda: 2*G() - sum(v[i]*d[i] for i in range(M))
    assert need() % 2 == 0
    pos = [i for i in range(1, M-1) if v[i] > 0]; neg = [i for i in range(1, M-1) if v[i] < 0]
    case = 'pos'
    if pos:
        # search nonneg k_i with sum v_i k_i = need/2
        tgt = need()//2
        reach = {0: {}}
        # greedy: use extended gcd by shifting along one pos and one neg
        from math import gcd
        coins = pos + neg
        L = max(abs(v[i]) for i in coins)
        frontier = [0]
        seen = {0: []}
        t0 = tgt
        # reduce large targets with one coin of the same sign
        big = (pos if t0 > 0 else neg)[0]
        pre = max(0, abs(t0)//abs(v[big]) - L - 2)
        t0 -= pre*v[big]
        while t0 not in seen:
            x = frontier.pop(0)
            for i in coins:
                y = x+v[i]
                if y not in seen and abs(y) <= abs(t0)+4*L*L+10:
                    seen[y] = seen[x]+[i]; frontier.append(y)
        d[big] += 2*pre
        for i in seen[t0]: d[i] += 2
    else:
        assert len(neg) == 1 and v[neg[0]] == -1
        if borders:
            case = 'oneneg-border'
            g0 = G()
            if g0 > 0: borders[0][4] += g0
        else:
            case = 'oneneg-noborder'
        assert G() <= 0, ('G>0', case, G())
        d[neg[0]] = 1-2*G()
    assert need() == 0
    assert all(d[i] >= abs(v[i]) and (d[i]-v[i]) % 2 == 0 for i in range(M))
    return g, M, d, borders, u, case

def check(nodes, edges, rho, g, M, d, borders, w, rng):
    q = (w-1)//2
    D = [w+x for x in d]
    n = len(nodes)
    nb = lambda i, off: sum(1 for j in nodes[i]['adj'] if rho[j] == rho[i]+off)
    down = [nb(i, 1)+nodes[i]['ext'] for i in range(n)]
    up = [nb(i, -1) for i in range(n)]
    # absolute bookkeeping: A = first number of main part of upper row, Bn = first free on other side, Fn = edges used
    A, Bn, Fn = 0, w, q  # row 0: balance o0 = Fn - A - Bn = q  (offset of the fan removed)
    Fn = A+Bn+q
    W = w
    places0 = W*(W-1)//2
    Sdown = places0 + q   # row 0: one edge each, q two
    Wi = [w]
    o = q
    stats = []
    for i in range(M):
        row = [x for x in range(n) if rho[x] == i]
        big = sorted((g[x], x) for x in row if nodes[x]['big'])
        o = Fn-A-Bn
        xs = [o+gg for gg, _ in big]
        # zone
        u_ = (xs[-1]-xs[0]) if xs else 0
        c = [w + rng.randrange(1, 40) for _ in xs]
        Zsum = 0
        if len(xs) == 1:
            Bn2 = Bn + c[0]; Fn2 = Fn + c[0]
        elif xs:
            Bn2 = Bn+sum(c)+u_; Fn2 = Fn+sum(c)+2*u_
            Zsum = sum(2*h*(o+gl)+h*(h-1)//2+h*nu+tau for r, gl, h, nu, tau in borders if r == i)
        else:
            Bn2, Fn2 = Bn, Fn
        sigma = Fn2 - A - Bn2
        assert sigma == o+u_
        tot = D[i]*sigma + D[i]*(D[i]-1)//2
        Uup = tot - Sdown            # sum of up*place in main part of row i+1
        # main size of row i+1
        nxt = [x for x in range(n) if rho[x] == i+1]
        e1 = sum(nodes[x]['e'] for x in nxt)
        u1 = 0
        bg = sorted(g[x] for x in nxt if nodes[x]['big'])
        if bg: u1 = bg[-1]-bg[0]
        if i+1 < M:
            num = D[i]+D[i+1]-e1+2*u1
            assert num % 2 == 0
            W1 = num//2
        else:
            W1 = w
        assert W1 >= w
        Fn3 = Fn2 + D[i]
        A, Bn, Fn = Bn2, A+W, Fn3
        W = W1; Wi.append(W1)
        o1 = Fn-A-Bn
        if i+1 < M:
            Zs1 = 0
            if len(bg) > 1:
                Zs1 = sum(2*h*(o1+gl)+h*(h-1)//2+h*nu+tau for r, gl, h, nu, tau in borders if r == i+1)
            Sall = W*(W-1) + sum(nodes[x]['e']*(o1+g[x]) for x in nxt) - Zs1
            Sdown = Sall - Uup
            # T-U in row i+1: counts and sum of ordinary nodes
            ordc = W-len(nxt)
            upord = D[i] - sum(up[x] for x in nxt)
            cnt = ordc - upord               # |T|-|U|
            ssum = (W*(W-1)//2 - sum(o1+g[x] for x in nxt)) - (Uup - sum(up[x]*(o1+g[x]) for x in nxt))
            # same count from the down side
            downord = D[i+1] - sum(down[x] for x in nxt)
            assert downord == ordc + cnt - 2*u1
            stats.append(abs(ssum - cnt*int(0) )/w)
            assert o1-q >= -10**9 and sigma-q >= 0 and W-(Fn-A-Bn-q) > 0
        else:
            assert o1 == q, ('o_M', o1-q)
            assert Uup == w*(w-1)//2, ('BALANCE', Uup - w*(w-1)//2)
    return max(stats) if stats else 0

if __name__ == '__main__':
    rng = random.Random(int(sys.argv[1]))
    N = int(sys.argv[2])
    from collections import Counter
    cnt = Counter(); ex = 0; mx3 = 0
    for it in range(N):
        nodes, edges, k = gen(rng, maxk=rng.choice([1, 2, 3, 4]), maxn=rng.choice([1, 2, 3, 5, 7]), pbig=rng.choice([0, .3, .7, 1]))
        if excluded(nodes, k): ex += 1; continue
        rho, c1 = rows(rng, nodes, k)
        if max(rho) > 300: cnt['skip'] += 1; continue
        paper = rng.random() < .5
        g, M, d, borders, u, c2 = small(nodes, edges, rho, paperg=paper)
        w = 10**60+1
        check(nodes, edges, rho, g, M, d, borders, w, rng)
        cnt[(c1, c2)] += 1
        maxbig = max([sum(1 for i, v in enumerate(nodes) if v['big'] and rho[i] == r) for r in set(rho)])
        mx3 += maxbig >= 2
    print('excluded', ex, 'with 2+ big in a row', mx3)
    for k_, v_ in sorted(cnt.items(), key=str): print(k_, v_)
