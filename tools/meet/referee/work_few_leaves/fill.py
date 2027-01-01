# Referee A. One window of few_leaves_B.md 2-5, stages filled by search (not by Lemma 7), pieces checked.
import random, sys, subprocess
from rows import gen, excluded, rows, small

def P(x, k):
    return sum((((x//3**i) % 3)+1) % 3 * 3**i for i in range(k))

class UF:
    def __init__(s): s.p = {}; s.cl = {}
    def copy(s):
        t = UF(); t.p = dict(s.p); t.cl = dict(s.cl); return t
    def f(s, x):
        while s.p.setdefault(x, x) != x:
            s.p[x] = s.p[s.p[x]]; x = s.p[x]
        return x
    def join(s, a, b):
        a, b = s.f(a), s.f(b)
        if a == b: return False
        if s.cl.get(a) is not None and s.cl.get(b) is not None: return False
        if s.cl.get(a) is None: s.cl[a] = s.cl.get(b)
        s.p[b] = a; return True

def build(nodes, edges, rho, g, M, d, borders, k, K, rng):
    w = 3**K; q = (w-1)//2; n = len(nodes)
    D = [w+x for x in d]
    nb = lambda i, off: sum(1 for j in nodes[i]['adj'] if rho[j] == rho[i]+off)
    down = [nb(i, 1)+nodes[i]['ext'] for i in range(n)]; up = [nb(i, -1) for i in range(n)]
    e = [sum(nodes[x]['e'] for x in range(n) if rho[x] == i) for i in range(M+1)]
    bigs = [sorted((g[x], x) for x in range(n) if rho[x] == i and nodes[x]['big']) for i in range(M+1)]
    u = [(b[-1][0]-b[0][0]) if b else 0 for b in bigs]
    W = [w]
    for i in range(1, M):
        W.append((D[i-1]+D[i]-e[i])//2+u[i])
    W.append(w)
    o = [q]
    for i in range(M): o.append(o[i]+u[i]+D[i]-W[i])
    assert o[M] == q
    place = {x: o[rho[x]]+g[x] for x in range(n)}
    assert all(0 <= place[x] < W[rho[x]] for x in place), 'F outside row'
    Z = [[] for _ in range(M+1)]; zone = [[] for _ in range(M+1)]
    for i in range(M):
        xs = [place[x] for _, x in bigs[i]]
        bs = [b for b in borders if b[0] == i]
        taken = {place[x] for x in range(n) if rho[x] == i}
        for j, b in enumerate(bs):
            _, gl, h, nu, tau = b; xj = o[i]+gl
            for att in range(100000):
                t = [-rng.randrange(5, 40) for _ in range(2)]+[rng.randrange(1, 30) for _ in range(h-3)]
                t.append(tau-sum(t)); rng.shuffle(t)
                if sum(y <= 0 for y in t) != 2 or len(set(t)) != h or max(map(abs, t)) > 80: continue
                pr = [(xj+t[r]+r, xj+t[r]-t[(r+1) % h]+(h if t[(r+1) % h] <= 0 else 0)) for r in range(h)]
                flat = [p for z in pr for p in z]
                if len(set(flat)) < len(flat) or taken & set(flat) or min(flat) < 0 or max(flat) >= W[i]: continue
                break
            else: raise Exception('zone')
            taken |= set(flat); Z[i] += flat; zone[i] += pr
    # T,U from the balance
    T = [set() for _ in range(M+1)]; Us = [set() for _ in range(M+1)]
    sigma = [o[i]+u[i] for i in range(M)]
    Sdown = w*(w-1)//2+q
    for i in range(M):
        tot = D[i]*sigma[i]+D[i]*(D[i]-1)//2
        Uup = tot-Sdown
        r = i+1
        F = [x for x in range(n) if rho[x] == r]
        if r == M:
            assert Uup == w*(w-1)//2; break
        Zs = sum(Z[r])
        Sdown = W[r]*(W[r]-1)+sum(nodes[x]['e']*place[x] for x in F)-Zs-Uup
        cnt = (W[r]-len(F))-(D[i]-sum(up[x] for x in F))
        ssum = (W[r]*(W[r]-1)//2-sum(place[x] for x in F))-(Uup-sum(up[x]*place[x] for x in F))
        bad = {place[x] for x in F} | set(Z[r])
        free = [p for p in range(8, w-8) if p not in bad]
        for att in range(10000):
            nU = rng.randrange(max(5, 5-cnt), max(5, 5-cnt)+12); nT = nU+cnt
            S = rng.sample(free, nT+nU); t, uu = S[:nT], S[nT:]
            pool = set(free)-set(S)
            for _ in range(3000):
                diff = ssum-(sum(t)-sum(uu))
                if diff == 0: break
                L, sg = (t, 1) if rng.random() < .5 else (uu, -1)
                a = rng.randrange(len(L)); tgt = L[a]+sg*diff
                if tgt not in pool: tgt = L[a]+(1 if sg*diff > 0 else -1)*rng.randrange(1, min(abs(diff), 60)+1)
                if tgt in pool and abs(ssum-(sum(t)-sum(uu))-sg*(tgt-L[a])) <= abs(diff):
                    pool.add(L[a]); pool.remove(tgt); L[a] = tgt
            if sum(t)-sum(uu) == ssum: break
        else: raise Exception('TU %d %d' % (cnt, ssum))
        T[r] = set(t); Us[r] = set(uu)
    return w, q, D, down, up, W, o, sigma, place, Z, zone, T, Us

def run(nodes, edges, rho, g, M, d, borders, k, K, rng):
    w, q, D, down, up, W, o, sigma, place, Z, zone, T, Us = build(nodes, edges, rho, g, M, d, borders, k, K, rng)
    n = len(nodes)
    at = {(rho[x], place[x]): x for x in range(n)}
    key = lambda r, p: ('F', at[(r, p)]) if (r, p) in at else (r, p)
    uf = UF()
    for x in range(n):
        a = uf.f(('F', x)); uf.cl[a] = nodes[x]['c']
    for a, b in edges: assert uf.join(('F', a), ('F', b)) or True
    uf = UF()
    for x in range(n): uf.p[('F', x)] = ('C', nodes[x]['c'])
    for c in range(k): uf.cl[uf.f(('C', c))] = c
    for x in range(q):   # fan arcs in the last fan row
        y = [y for y in range(w) if y != q and y != x and P(x, K)+P(y, K) == w-2] if x != q else []
    for x in range(w):
        for y in range(x+1, w):
            if x != q and y != q and P(x, K)+P(y, K) == w-2: assert uf.join(key(0, x), key(0, y))
    changed = 0
    for i in range(M):
        US = []; LS = []
        cl = [(a, b) if rho[a] == i else (b, a) for a, b in edges if min(rho[a], rho[b]) == i]
        cu = {a: 0 for a, _ in cl}; cd = {b: 0 for _, b in cl}
        for a, b in cl: cu[a] += 1; cd[b] += 1
        for p in range(W[i]):
            if (i, p) in at: m = down[at[(i, p)]]-cu.get(at[(i, p)], 0)
            elif p in Z[i]: m = 0
            elif i == 0: m = 2 if p == q else 1
            else: m = 2 if p in T[i] else 0 if p in Us[i] else 1
            US += [p]*m
        for p in range(W[i+1]):
            if (i+1, p) in at: m = up[at[(i+1, p)]]-cd.get(at[(i+1, p)], 0)
            else: m = 0 if p in T[i+1] else 2 if p in Us[i+1] else 1
            LS += [p]*m
        ban = [place[a]+place[b] for a, b in cl]
        assert len(set(ban)) == len(ban)
        assert len(US) == len(LS) == D[i]-len(cl), (i, len(US), len(LS), D[i]-len(cl))
        assert sum(US)+sum(LS)+sum(ban) == D[i]*sigma[i]+D[i]*(D[i]-1)//2, 'stage total'
        for att in range(60):
            inp = '%d %d %d %d\n' % (rng.randrange(1 << 30), len(US), sigma[i], len(ban)) + ' '.join(map(str, US+LS+ban))
            r = subprocess.run(['./match'], input=inp, capture_output=True, text=True, timeout=120)
            if r.returncode: raise Exception('stage unsolved %d %s' % (i, r.stderr[-100:]))
            E = [tuple(map(int, l.split())) for l in r.stdout.split('\n') if l]
            assert sorted([a+b for a, b in E]+ban) == list(range(sigma[i], sigma[i]+D[i]))
            v = uf.copy()
            ok = all(v.join(key(i, a), key(i+1, b)) for a, b in E)
            if ok:
                for j, (p1, p2) in enumerate(zone[i]):
                    zn = ('z', i, j)
                    ok = ok and v.join(zn, key(i, p1)) and v.join(zn, key(i, p2))
            if ok: uf = v; break
        else: raise Exception('no acyclic stage %d' % i)
    strands = {}
    for p in range(W[M]):
        c = uf.cl.get(uf.f((M, p)))
        if c is not None: strands[c] = strands.get(c, 0)+1
    for c in range(k):
        out = sum(v['ext'] for v in nodes if v['c'] == c)
        assert strands.get(c, 0) == out, ('strands', c, strands.get(c, 0), out)
    return dict(M=M, D=[x-w for x in D], nodes=n, clusters=k, bigrow=max(sum(1 for _, x in b) for b in [[(0, x) for x in range(n) if rho[x] == r and nodes[x]['big']] for r in set(rho)]), zones=sum(map(len, zone))//1)

if __name__ == '__main__':
    import time
    rng = random.Random(int(sys.argv[1])); K = int(sys.argv[2]); t0 = time.time(); good = fail = 0
    while time.time()-t0 < 450 and good < 20:
        nodes, edges, k = gen(rng, maxk=rng.choice([2, 3, 4]), maxn=rng.choice([2, 3, 4, 5]), pbig=.8)
        if excluded(nodes, k): continue
        rho, c1 = rows(rng, nodes, k)
        bigrow = max(sum(1 for i, v in enumerate(nodes) if v['big'] and rho[i] == r) for r in set(rho))
        if bigrow < (3 if good % 2 == 0 else 2) or max(rho) > 12: continue
        g, M, d, borders, u, c2 = small(nodes, edges, rho, paperg=False)
        if max(d) > 3**K//5: continue
        try:
            info = run(nodes, edges, rho, g, M, d, borders, k, K, rng); good += 1; print(c1, c2, info, flush=True)
        except Exception as ex:
            fail += 1; print('FAIL', c1, c2, repr(ex)[:200], flush=True)
    print('good', good, 'fail', fail)
