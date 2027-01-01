"""Checks for notes/proofs/opening_v2.md, from the definitions.  python3 opening_v2_check.py
1. Route B with both starts, sites put in alternately (feeder, other hub, forced), step 30L.
2. Section 6: the closed set D has fewer nodes than there are balls, every other node sees <= 1.
3. Section 5: a contact's number shifted by a, with noise of width R, moves its law by <= 2a/(R+1) atoms.
4. The parity example: no graceful labelling has the hub on an odd number."""
import random, bisect, itertools
import networkx as nx

def sites(k, step, off, rng):
    lab, have, used, feed = [], set(), set(), []
    def put(nb):
        s = 0
        while True:
            p = off+step*s; d = [abs(p-lab[a]) for a in nb]
            if p not in have and len(set(d)) == len(d) and not used & set(d): break
            s += 1
        assert s <= 5*len(lab)
        used.update(d); lab.append(p); have.add(p); return len(lab)-1
    for r in range(k):
        for kind in 'fh':
            old = len(lab)
            nb = [rng.randrange(old)] if old and rng.random() < .4 else []
            a = put(nb)
            if kind == 'f': feed.append(a)
            if old and not nb and rng.random() < .7: put([a, rng.randrange(old)])
    F = sorted(lab[a] for a in feed)
    assert all(F[r] <= off+20*r*step for r in range(k))
    return F, have

def route_B(S, sizes, L, start, rng):
    step = 30*L; off, X = (1, 1) if start == 1 else (2, 2)
    F, Z = sites(len(sizes), step, off, rng)
    Y = S-X
    paid, right, left = bytearray(S), bytearray(Y+3), set(Z)
    def R(b): assert not right[b]; right[b] = 1
    def Lf(a): assert a not in left; left.add(a)
    def pay(a, b): assert not paid[a+b]; paid[a+b] = 1
    if start == 1:
        for a in (0, 2): Lf(a)
        E = [(0, 1), (0, 0), (2, 0)]
    else:
        for a in (3, 0, 1): Lf(a)
        E = [(3, 0), (0, 0), (0, 1), (1, 1)]
    R(0); R(1)
    for e in E: pay(*e)
    v = {0: 1}; spare = []; gl = []; xs = []; fill = 0
    y = 2; r = 0; end = 2+sizes[0]; fresh = None
    ends = list(itertools.accumulate(sizes, initial=2))[1:]
    p = lambda w: F[bisect.bisect_right(ends, w)]
    while y < Y or y+F[min(r, len(F)-1)] < S:
        if y == ends[r]:
            r += 1; ptr = 0
            for h in range(y+F[r-1], min(y+F[r], S)):
                for t, u in enumerate(spare):
                    if 2*u > y: raise SystemExit('no centre')
                    k = bisect.bisect_left(gl, h-u)
                    if h-u in left or (k < len(gl) and gl[k]-(h-u) < L) or (k and h-u-gl[k-1] < L): continue
                    break
                spare.pop(t); Lf(h-u); gl.insert(k, h-u); pay(h-u, u)
        if y % L == 0:
            i = y//L; j = 3*i//4
            fresh = rng.choice([w for w in range(y, y+L//4) if w+p(w)-v[j] not in left])
        R(y)
        q = F[r]
        if y+q >= S: fill += 1
        elif y == fresh:
            v[i] = y; a = y+q-v[j]; Lf(a); xs.append(a); pay(a, v[j])
            if i % 3: spare.append(y)
        else: pay(q, y)
        y += 1
    assert all(paid) and all(right[:Y]) and all(a in left for a in range(X))
    assert start == 1 or all(z % 2 == 0 for z in Z)
    inner = sorted(a for a in left if a >= X)
    assert all(c <= 5*(a+1)/L+8 for c, a in enumerate(inner, 1))
    O = [u for u in spare if 5*u < S]                       # the set of offers
    # the proof's S/(10L) needs jumps <= S/(1000L)+2, false at this size; test the count behind it
    assert len(O) >= 2*S/(15*L)-len(gl)-2
    worst = min(sum(S+j-u not in left for u in O)/len(O) for j in range(0, S//10, S//2000))
    assert worst >= .5
    return dict(start=start, feeders=len(sizes), sites=len(Z), jumps=len(gl), fresh=len(xs), fillers=fill,
                beyond=sum(right[Y:]), offers=len(O), can_pay=round(worst, 4))

def closure(rng):
    n = rng.randrange(60, 400); m = rng.choice([1, 3, 40])
    T = nx.Graph()
    for v in range(1, n): T.add_edge(v, rng.randrange(max(0, v-m*3), v) if rng.random() < .7 else rng.randrange(min(v, 4)))
    balls, used = [], set()
    for c in rng.sample(range(n), n):
        b = set(nx.single_source_shortest_path_length(T, c, rng.choice([0, 1, 2])))
        if len(b) < 12 and not b & used and not any(w in used for x in b for w in T[x]): balls.append(b); used |= b
    miss = {v for v in T if v not in used and rng.random() < .8}
    D = set()
    while True:
        new = [v for v in miss-D if sum(w in D or w in used for w in T[v]) >= 2]
        if not new: break
        D.add(new[0])
    assert len(D) < max(1, len(balls)), (len(D), len(balls))
    return len(D), len(balls)

def shift(rng):
    H = 2000; R = rng.randrange(50, 200); a = rng.randrange(0, R)
    w = [rng.choice([.2, 1, 1.8]) for _ in range(H)]; s = sum(w); w = [x/s for x in w]; top = max(w)
    pre = [0]+list(itertools.accumulate(w))
    I = lambda lo, hi: pre[max(0, min(H, hi+1))]-pre[max(0, min(H, lo))]
    assert all(abs(I(j+a-R, j+a)-I(j-R, j))/(R+1) <= 2*a*top/(R+1)+1e-12 for j in range(-R, H+R))

def parity():
    E = [(0, 1), (0, 2), (0, 3), (0, 4), (4, 5), (4, 6)]; hub = set()
    for p in itertools.permutations(range(7)):
        if len({abs(p[a]-p[b]) for a, b in E}) == 6: hub.add(p[0])
    assert hub and all(h % 2 == 0 for h in hub); return sorted(hub)

if __name__ == '__main__':
    rng = random.Random(1)
    print('parity: the hub of the 7-node tree gets only', parity())
    for _ in range(200): shift(rng)
    res = [closure(rng) for _ in range(3000)]
    print('closure: 3000 trees, largest |D|/balls', max(d/b for d, b in res if b), 'non-empty', sum(d > 0 for d, _ in res))
    for start in (1, 2):
        for seed in range(2):
            print(route_B(14_000_000, [5_000_000, 4_500_000, 9_000_000], 64, start, random.Random(seed)))
