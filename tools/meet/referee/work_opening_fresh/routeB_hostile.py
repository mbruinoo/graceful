"""Route B of Lemma O2 on real trees with a hostile set E. Written from the text of opening_B.md only.
Constants are scaled down (L=32, step 64, feeders of 9000 or 30000 usable neighbours), so this tests
the construction, not the inequalities. Everything is checked from the edges of the finished tree.
E is put next to feeders, inside fed components (several in one), next to centres, and in pairs with one
common neighbour (forced nodes). Then pieces are missed at random and section 9 (a)-(c) is checked."""
import random, sys
from collections import deque
L, STEP, G = 32, 64, 60            # busy: degree above G

def build(rng, k, m, comb, even):
    adj = []
    def node(p=None):
        adj.append([]); v = len(adj)-1
        if p is not None: adj[p].append(v); adj[v].append(p)
        return v
    hubs = []
    last = None
    for _ in range(k):
        h = node(last); hubs.append(h)
        for _ in range(m+rng.randrange(m//4)):
            c = node(h); r = rng.random()
            if r < .3: node(c); node(c)
            elif r < .4 and not even: node(c)
            elif r < .45:
                a = node(c); node(c); node(a); node(a)
        last = h
        for _ in range(rng.randrange(3)): last = node(last); node(last)
    # short combs (spine nodes with one leaf each) hung at hubs, so that a hub that is no site may touch many balls
    for _ in range(comb//14):
        p = rng.choice(hubs)
        for i in range(14):
            p = node(p); node(p)
            if not even and rng.random() < .1: node(p)
        node(p)
    return adj, hubs

def near(adj, busy, srcs, r):
    d = {s: 0 for s in srcs}; q = deque(srcs)
    while q:
        v = q.popleft()
        if d[v] == r: continue
        for w in adj[v]:
            if not busy[w] and w not in d: d[w] = d[v]+1; q.append(w)
    return d

def run(seed, k, m, comb, even, one=False, quiet=False):
    rng = random.Random(seed); adj, hubs = build(rng, k, m, comb, even)
    n = len(adj); N = n-1; deg = [len(a) for a in adj]; busy = [d > G for d in deg]
    touch = [not busy[v] and any(busy[w] for w in adj[v]) for v in range(n)]
    comp = [-1]*n; cn = []
    for v in range(n):
        if busy[v] or comp[v] >= 0: continue
        c = len(cn); st = [v]; comp[v] = c; L0 = []
        while st:
            x = st.pop(); L0.append(x)
            for w in adj[x]:
                if not busy[w] and comp[w] < 0: comp[w] = c; st.append(w)
        cn.append(L0)
    out = [sum(busy[w] for x in c for w in adj[x]) for c in cn]
    S = int(.6*m*(1 if one else k))
    # hostile E
    E = set(v for v in range(n) if even and deg[v] % 2 == 0)
    spine = [v for v in range(n) if not busy[v] and not touch[v] and deg[v] >= 2 and all(not touch[w] for w in adj[v])]
    for h in hubs[:1] if quiet else hubs:        # quiet: the other hubs stay out of the sites
        nb = [w for w in adj[h] if not busy[w] and deg[w] == 3]
        for c in rng.sample(nb, 3): E.update(cn[comp[c]][:3])
        E.update(rng.sample(adj[h], 2))
    for v in rng.sample(spine, 12):
        a, b = rng.sample(adj[v], 2); E.update((a, b))        # v becomes forced
    if not quiet and rng.random() < .5: E.update(hubs)
    # centres
    block = set(); W = [v for v in spine if comp[v] >= 0]; rng.shuffle(W); cen = []
    need = S//L+600
    for v in W:
        if v in block: continue
        cen.append(v); block.update(near(adj, busy, [v], 9))
        if len(cen) == need: break
    assert len(cen) == need, 'combs too short'
    cc = {comp[v] for v in cen}; ec = {comp[v] for v in E if not busy[v]}
    us = {h: [w for w in adj[h] if not busy[w] and out[comp[w]] == 1 and len(cn[comp[w]]) <= 50
              and comp[w] not in cc and comp[w] not in ec] for h in hubs}
    feeders = [max(hubs, key=lambda h: len(us[h]))] if one else hubs[:]
    # sites
    site = {}; order = sorted(E, key=lambda v: -deg[v]); lens = set(); used = set(); cntf = 0
    def put(v):
        ns = [w for w in adj[v] if w in site]; z = 0
        while True:
            l = [abs(z-site[w]) for w in ns]
            if z not in used and len(set(l)) == len(l) and not lens & set(l): break
            z += STEP
        assert len(ns) <= 2 and z <= 5*max(len(site), 0)*STEP
        site[v] = z; used.add(z); lens.update(l)
    def choose(v):
        nonlocal cntf
        if v in site: return
        put(v); q = deque(adj[v])
        while q:
            w = q.popleft()
            if w not in site and sum(x in site for x in adj[w]) >= 2:
                put(w); cntf += 1; q.extend(adj[w])
    for i in range(max(len(feeders), len(order))):
        if i < len(feeders): choose(feeders[i])
        if i < len(order): choose(order[i])
    for j, v in enumerate(order, 1): assert site[v] <= 20*j*STEP
    assert all(v in site or sum(w in site for w in adj[v]) <= 1 for v in range(n))
    feeders.sort(key=lambda h: site[h]); assert site[feeders[0]] == 0
    nb = [v for v in site if not busy[v]]
    bad = near(adj, busy, nb, 4); cen = [c for c in cen if c not in bad]
    far = near(adj, busy, cen+nb, 12)
    W1 = {v for v in spine if v not in far}
    q3 = next(v for v in range(n) if not busy[v] and sum(w in W1 for w in adj[v]) >= 2)
    q2, q4 = [w for w in adj[q3] if w in W1][:2]
    q1 = next(w for w in adj[q2] if w != q3); q5 = next(w for w in adj[q4] if w != q3)
    for h in us: us[h] = [w for w in us[h] if comp[w] != comp[q3]]
    lab = {}; left = {}; balls = []
    def ball(src, r): balls.append(set(near(adj, busy, src, r)))
    def PL(v, a): assert v not in lab and a not in left; lab[v] = a; left[a] = v
    def PR(v, b): assert v not in lab; lab[v] = N-b; right[b] = v
    right = {}
    if even:
        X = 2; q6 = next(w for w in adj[q4] if w not in (q3, q5))
        PL(q1, 3); PR(q2, 0); PL(q3, 0); PR(q4, 1); PL(q5, 1); spare = {0: [q6]}; ball([q1, q2, q3, q4, q5, q6], 1)
    else:
        X = 1; PR(q2, 1); PL(q3, 0); PR(q4, 0); PL(q5, 2); spare = {0: [q1]}; ball([q1, q2, q3, q4, q5], 1)
    for v, z in site.items(): PL(v, X+z)
    Y = S-X; fd = []
    for h in feeders: fd += [(h, w) for w in us[h]]
    assert len(fd) > S
    F = lambda y: fd[y-2][0]; p = lambda y: X+site[F(y)]
    vv = {0: 1}; jumps = []; usedj = set(); pool = cen[:]; fresh = {}; xs = []
    y = 2; fed = []; fill = 0
    while y < Y:
        if y % L == 0 and y//L >= 1:
            i = y//L; win = range(y, y+L//4)
            if win[-1] < Y and all(v+p(v) < S for v in win) and max(vv) == i-1:
                vj = vv[3*i//4]
                c = [v for v in win if v+p(v)-vj not in left]; assert c
                v = rng.choice(c); vv[i] = v; fresh[v] = i
        if y > 2 and F(y) != F(y-1):
            for h in range(y+p(y-1), min(S, y+p(y))):
                ok = [i for i in vv if i % 3 and vv[i] <= y/2 and i not in usedj and h-vv[i] not in left
                      and all(abs(h-vv[i]-z) >= L for z in jumps)]
                assert ok, 'jump cannot be paid'
                i = rng.choice(ok); usedj.add(i); PL(spare[i].pop(), h-vv[i]); jumps.append(h-vv[i])
        if y in fresh:
            i = fresh[y]; c = pool.pop(); PR(c, y); ball([c], 2); spare[i] = adj[c][:2]
            j = 3*i//4; x = y+p(y)-vv[j]; PL(spare[j].pop(), x); xs.append(x)
        elif y+p(y) >= S:
            c = pool.pop(); PR(c, y); ball([c], 2); fill += 1
        else: PR(fd[y-2][1], y); fed.append(fd[y-2][1])
        y += 1
    # --- check from the edges ---
    assert len(set(lab.values())) == len(lab)
    assert all(a in left for a in range(X)) and all(b in right for b in range(Y)) and max(right) < Y
    paid = {}; 
    for v in lab:
        for w in adj[v]:
            if w < v and w in lab:
                l = abs(lab[v]-lab[w])
                if v in site and w in site: assert l < N-S; l = -l   # (below S needs the true constants)
                assert l not in paid; paid[l] = 1
    assert {N-l for l in paid if l > 0} == set(range(S))
    bn = {}
    for i, b in enumerate(balls):
        for v in b: assert v not in bn and v not in site and not busy[v]; bn[v] = i
    for v in bn:
        for w in adj[v]: assert w not in bn or bn[w] == bn[v]
    fc = {comp[v] for v in fed}
    for v in lab:
        assert v in site or v in bn or comp[v] in fc
        if v in bn: assert all(w in bn for w in adj[v])
    assert all(x not in site for c in fc for x in cn[c])
    off = [i for i in vv if i % 3 and vv[i] < S/5 and i not in usedj]
    low = min(sum(S+j-vv[i] not in left for i in off) for j in range(0, S//10+1, 7)) if off else 0
    assert 2*low >= len(off)
    if even: assert all(lab[v] % 2 == 0 for v in site)
    if one: assert not jumps and not fill
    # --- section 9: miss pieces, build D ---
    free = [v for v in range(n) if v not in site and v not in bn and (busy[v] or comp[v] not in fc)]
    fs = set(free); s = rng.choice(free); U = set(); seen = set()
    for v in free:
        if v in seen: continue
        st = [v]; seen.add(v); P = []
        while st:
            x = st.pop(); P.append(x)
            for w in adj[x]:
                if w in fs and w not in seen: seen.add(w); st.append(w)
        if s in P or rng.random() < .5: U.update(P)
    U.discard(s); D = set(); q = deque(U)
    while q:
        v = q.popleft()
        if v in U and v not in D and sum(w in D or w in bn for w in adj[v]) >= 2: D.add(v); q.extend(adj[v])
    assert not D or len(D) < len(balls)
    done = set(lab) | (set(free)-U-{s}); mx = 0; seenD = set()
    for r in sorted(D):
        if r in seenD: continue
        q = deque([r]); seenD.add(r)
        while q:
            v = q.popleft(); mx = max(mx, sum(w in done for w in adj[v])); done.add(v)
            for w in adj[v]:
                if w in D and w not in seenD: seenD.add(w); q.append(w)
    assert mx <= 2 and all(sum(w in D or w in bn for w in adj[v]) <= 1 for v in U-D)
    print(f'seed {seed} n={n} S={S} start {2 if even else 1} feeders {len(feeders)} E {len(E)} forced {cntf} '
          f'sites {len(site)} jumps {len(jumps)} fillers {fill} offers {len(off)}/{low} balls {len(balls)} D {len(D)} sees {mx}', flush=True)

for s in range(4):
    run(s, 1, 9000, 24000, s % 2 == 1, one=True)
    run(10+s, 3, 30000, 110000, s % 2 == 1)
    run(20+s, 3, 9000, 48000, s % 2 == 1, one=True)
    run(30+s, 8, 9000, 100000, s % 2 == 1, one=True, quiet=True)
