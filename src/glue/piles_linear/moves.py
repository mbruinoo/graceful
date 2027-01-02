#!/usr/bin/env python3
"""notes/zero_piles_linear.md, section 4: the steps after the start, where some nodes stand on numbers that are not 0 mod 4.
(a) remainders: a random kept tree, some nodes odd; leaves of a site on 1 mod 4 bring the four remainders into balance, and the number of
    leaves used has the parity the note says.   (b) putting back whole branches, with pairs at nodes on any remainder.
(c) the block that uses up all sites on numbers that are not 0 mod 4.   Every length is computed from the two numbers of its edge."""
import random, sys, collections
def part_a(rng):
    Q = 4*rng.randrange(20000, 30000); a = 4*rng.randrange(200, 400); r = rng.randrange(4); N = Q+2*a+r; b = a+Q
    h = rng.randrange(6, 40); par = [None]+[rng.randrange(i) for i in range(1, h)]; deg = [0]*h
    for i in range(1, h): deg[i] += 1; deg[par[i]] += 1
    loose = set(rng.sample(range(h), 4)); hlp = h-1; loose.add(hlp)
    f = {}; used = set(); lens = set()
    for i in range(h):
        while True:
            x = rng.choice([a, b])+4*rng.randrange(-60, 60)
            if i in loose: x += 1 if i == hlp else rng.randrange(4)
            if x in used or (i and abs(x-f[par[i]]) in lens): continue
            f[i] = x; used.add(x)
            if i: lens.add(abs(x-f[par[i]]))
            break
    pile = {i: rng.randrange(50) for i in loose}                      # piles of the loose sites
    pile[hlp] += 2000
    # parity that a graceful labelling of the whole tree needs: sum over nodes of even degree (all other nodes have number 0 mod 4)
    W = [i for i in loose if (deg[i]+pile[i]) % 2 == 0]
    if sum(f[i] for i in W) % 2: return None
    dep = lambda x: (x-a) % 4 if x-a < Q/2 else (Q-(x-a)) % 4          # depth, mod 4, of a number and of a length
    dlen = lambda l: l % 4 if l < Q/2 else (Q-l) % 4
    I = collections.Counter(dep(x) for x in range(N+1) if x not in used); O = collections.Counter(dlen(l) for l in range(1, N+1) if l not in lens)
    fi = {x for x in range(a, b+1) if x not in used}; fo = {l for l in range(1, Q+1) if l not in lens}
    def leaf(site, x):
        l = abs(x-f[site]); assert x in fi and l in fo; fi.remove(x); fo.remove(l); I[dep(x)] -= 1; O[dlen(l)] -= 1
    def step(site, e, want):                                           # one leaf with input depth = e mod 4 and output depth = want
        for _ in range(100000):
            x = rng.choice([a, b])+rng.randrange(-5000, 5000)
            if x in fi and dep(x) == e and abs(x-f[site]) in fo and abs(abs(x-f[site])-Q/2) > 500 and dlen(abs(x-f[site])) == want: leaf(site, x); return
        raise AssertionError
    for i in loose:                                                    # every loose site but the helper: one leaf if its pile is odd
        if i != hlp and pile[i] % 2:
            while True:
                x = rng.choice([a, b])+rng.randrange(-5000, 5000)
                if x in fi and abs(x-f[i]) in fo and abs(abs(x-f[i])-Q/2) > 500: leaf(i, x); break
    ends = lambda: [I[e]-O[e] for e in range(4)]
    n = 0; assert sum(ends()) == 0
    for _ in range(4000):
        d = ends()
        plus = [e for e in range(4) if d[e] > 0]
        if not plus: break
        e = plus[0]; t = next(x for x in (1, 3, 2) if d[(e+x) % 4] < 0); step(hlp, e, (e+(1 if t < 3 else 3)) % 4); n += 1
    assert not any(ends())
    return n % 2, pile[hlp] % 2
def part_b(rng):
    Q = 4*10**9; a = 4000; b = a+Q; Z = 4*10**7; I = 8000
    old = {}; kids = collections.defaultdict(list); names = [0]
    def new(): names[0] += 1; return names[0]
    def branch(depth):
        x = new(); kids[x] = [branch(depth+1) for _ in range(rng.choice([0, 1, 1, 2, 3]) if depth < 7 else 0)]; return x
    def height(x): return 0 if not kids[x] else 1+max(map(height, kids[x]))
    co = {}; roots = []
    for _ in range(8):
        x = new(); roots.append(x); co[x] = rng.choice([4*rng.randrange(-900, 900) or 4, rng.randrange(-3900, 3900)])
        while list(co.values()).count(co[x]) > 1 or -co[x] in co.values() or co[x] == 0: co[x] = rng.randrange(-3900, 3900)
        kids[x] = [branch(1) for _ in range(rng.randrange(6))]
        if co[x] % 4 == 0: small = [c for c in kids[x] if height(c) <= 1]
        if len(kids[x]) % 2 and (co[x] % 4 or height(x) < 3): kids[x].append(branch(1)) if co[x] % 4 else kids[x].pop()
    helper = {}
    for rho in (1, 2, 3):
        L = []
        while len(L) < 3:
            c = 4*rng.randrange(-900, 900)+rho
            if c not in co.values() and -c not in co.values() and c not in L and -c not in L: L.append(c)
        helper[rho] = L
    size = set(); I_used = []; O_used = []; nleaf = [0]
    num = lambda p: a+p if p > 0 else b+p
    def put(edges, low=4):                                                    # edges: (new coordinate, coordinate above)
        new_ = [abs(x) for x, _ in edges]
        if len(set(new_)) < len(new_) or any(s in size or s <= low*I or s > Z for s in new_): return False
        assert sorted(new_) == sorted(abs(x-p) for x, p in edges), edges
        size.update(new_)
        for x, p in edges: I_used.append(num(x)); O_used.append(abs(num(x)-(a+p if p > 0 and abs(p) > I else b+p if abs(p) > I else ref[p])))
        return True
    ref = {}
    for x in list(co): ref[co[x]] = (rng.choice([a, b])+co[x])
    for L in helper.values():
        for c in L: ref[c] = rng.choice([a, b])+c
    def par(p): return 4*rng.randrange(I, Z//256)*(1 if p > 0 else -1)
    todo = list(roots); put_back = 0
    while todo:
        u = todo.pop(); p = co[u]; K = list(kids[u]); rng.shuffle(K)
        if len(K) % 2:
            t = next((c for c in K if height(c) >= 2), None)
            if t is not None:
                c2 = max(kids[t], key=height); c3 = kids[c2][0]; x = par(p)
                while not put([(x, p), (p-x, x), (p-2*x, p-x)]): x = par(p)
                co[t], co[c2], co[c3] = x, p-x, p-2*x; K.remove(t); kids[t].remove(c2); kids[c2].remove(c3); todo += [t, c2, c3]
            else:
                assert p % 4 == 0 and abs(p) > I, 'a half at a kept node'
                t = K.pop()
                if not put([(p//2, p)], 1): return None
                co[t] = p//2; todo.append(t)
                if len(kids[t]) % 2:
                    l = kids[t].pop()
                    if not put([(p//4, p//2)], 1): return None
        K.sort(key=lambda c: len(kids[c]) > 0)
        while K:
            c, d = K.pop(), K.pop()                                    # leaves last, so at most one pair is mixed
            if p % 4 and kids[d]:
                eta = next(e for e in helper[p % 4] if abs(e) != abs(p)); nleaf[0] += 2
                while True:
                    x = par(p)
                    if put([(x, p), (p-eta-x, p), (p-x, eta), (eta+x, eta)]): break
                co[c], co[d] = x, p-eta-x; assert co[d] % 4 == 0
            else:
                while True:
                    x = par(p)
                    if put([(x, p), (p-x, p)]): break
                co[c], co[d] = x, p-x
            todo += [c, d]
    assert len(set(I_used)) == len(I_used) and len(set(O_used)) == len(O_used)
    depi = collections.Counter(min(x-a, b-x) for x in I_used); depo = collections.Counter(min(l, Q-l) for l in O_used)
    assert depi == depo and max(depi.values()) == 1
    return len(I_used), nleaf[0]
def hall(D):
    """M. Hall: arrows i -> i-d for d in D, tails different, heads different mod len(D)+1 (insertion as in Theorem F, section 7.2)"""
    m = len(D)+1; head = {}; tail_of = {}
    for d in D:
        fr = [x for x in range(m) if x not in tail_of][:2]; u, v = fr; e = d
        while True:
            x = (u-e) % m
            # arrow written tail -> tail+e here; signs are turned at the end
            if x in head:
                w, e2 = head[x]; del tail_of[w]; head[x] = (u, e); tail_of[u] = x; u, v, e = v, w, e2
            else: head[x] = (u, e); tail_of[u] = x; break
    return [(x, e) for x, (u, e) in head.items()]
def part_c(rng):
    Q = 4*rng.randrange(50000, 60000); a = 4000; b = a+Q; W = 300; M = 2000; mu = 40
    def sites(): return [(d, 2*rng.randrange(1, rng.choice([5, 40, 400]))) for d in {rng.randrange(-W, W) for _ in range(12)}-{0}]
    fi = set(range(a+M, b-M+1)); fo = set(range(M, Q-M+1)); J = M; donor = collections.Counter()
    L = lambda j: j; H = lambda j: Q-j
    for side in ('high', 'low'):
        S = sites(); D = [d for d, c in S for _ in range(c//2)]; n = len(D); rng.shuffle(D); s = J+W; cnt = collections.Counter()
        for i, e in hall([-d for d in D]):
            d = -e; i += s; g = (b if side == 'high' else a)+d
            for x, l in (((a+L(i)), (H(i-d) if side == 'high' else L(i-d))), (a+H(i-d), (L(i) if side == 'high' else H(i)))):
                assert abs(x-g) == l and x in fi and l in fo; fi.remove(x); fo.remove(l); cnt[d] += 1
        assert cnt == collections.Counter(dict(S))
        J2 = s+n+W+1
        for sd in 'LH':                                                # what is over, one side at a time, by donors of the other kind
            inn = [j for j in range(J, J2) if a+(L(j) if sd == 'L' else H(j)) in fi]
            osd = sd if side == 'high' else 'HL'['LH'.index(sd)]
            out = [j for j in range(J, J2) if (L(j) if osd == 'L' else H(j)) in fo]
            assert inn == out and sum(1 for j in inn if J+3*W < j < J2-3*W) <= 1, (len(inn), len(out))
            cells = collections.defaultdict(list)
            for j in inn: cells[(j % 4, (j//4)//(mu+1))].append(j)
            for (e, _), c in cells.items():
                for j, l in zip(c, reversed(c)):
                    i = (j-l)//4; assert abs(i) <= mu
                    if osd == sd: g = a+4*i if sd == 'L' else a-4*i
                    else: g = b+4*i if sd == 'L' else b-4*i
                    if osd == sd and sd == 'H': g = a+4*((l-j)//4)
                    if osd != sd: g = b+(j-l) if sd == 'L' else b+(l-j)
                    x = a+(L(j) if sd == 'L' else H(j)); ln = L(l) if osd == 'L' else H(l)
                    assert abs(x-g) == ln and x in fi and ln in fo; fi.remove(x); fo.remove(ln); donor[g] += 1
        J = J2
    assert fi == set(range(a+J, b-J+1)) and fo == set(range(J, Q-J+1))
    return max(donor.values())
if __name__ == '__main__':
    n = int(sys.argv[1]); rng = random.Random(7); A = [x for x in (part_a(rng) for _ in range(n)) if x]
    assert all(x[0] == x[1] for x in A); print('(a)', len(A), 'kept trees balanced; the helper always used a number of leaves of the parity of its pile')
    B = [x for x in (part_b(rng) for _ in range(n)) if x]; print('(b)', len(B), 'forests put back,', sum(x[0] for x in B), 'numbers,', sum(x[1] for x in B), 'of them helper leaves')
    C = [part_c(rng) for _ in range(n)]; print('(c)', len(C), 'blocks; a donor spent at most', max(C), 'leaves')
