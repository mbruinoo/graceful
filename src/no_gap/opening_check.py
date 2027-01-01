"""Runs the three routes of notes/opening_all_degrees.md on numbers and checks the result
from the definition: every place 0..S-1 paid exactly once, no number used twice, every
spare neighbour used at most once, few inner numbers near the ends.
The constants here are far smaller than in the proof.   python3 opening_check.py"""
import random, bisect, sys

def sites(k, step, off, rng):
    """labels of k feeders and the forced nodes: a random forest with closure on paper;
    each new site has at most 2 earlier neighbours; lengths between sites distinct."""
    lab, used, feeders = [], set(), []
    def put(nb):
        s = 0
        while True:
            p = off + step*s
            d = [abs(p-lab[a]) for a in nb]
            if p not in lab and len(set(d)) == len(d) and not used & set(d): break
            s += 1
        assert s <= 5*len(lab)
        used.update(d); lab.append(p); return len(lab)-1
    for r in range(k):
        nb = [rng.randrange(len(lab))] if lab and rng.random() < .5 else []
        f = put(nb); feeders.append(f)
        if r and rng.random() < .5 and not nb:
            put([f, rng.randrange(f)])          # forced: one new, one old neighbour
    F = sorted(lab[f] for f in feeders)
    assert all(F[r] <= off+10*(r+1)*step for r in range(k))
    return F, set(lab)

def verify(S, edges, left, right, Y, inner_left, bound):
    assert sorted(a+b for a, b in edges) == list(range(S))
    assert len(left) == len(set(left)) and len(right) == len(set(right))
    assert set(range(Y)) <= set(right)
    il = sorted(inner_left)
    for c, r in enumerate(il, 1):
        assert c <= bound(r+1), (c, r)

def route_A(S, rho, step, rng):
    sizes, tot = [], 0
    while tot < S: sizes.append(rho*rng.choice([1, 1, 1, 2, 5, 20])); tot += sizes[-1]
    F, Z = sites(len(sizes), step, 0, rng)
    edges, gaps, free, lab = [], [], set(), set(Z)
    y, nfill = 0, 0
    for r, c in enumerate(sizes):
        if r:
            for h in range(y+F[r-1], min(y+F[r], S)):
                u = next(u for u in range(h//2, -1, -1) if u in free and h-u not in lab)
                free.discard(u); lab.add(h-u); gaps.append(h-u); edges.append((h-u, u))
        for _ in range(c):
            if y >= S: break
            if y+F[r] < S: edges.append((F[r], y)); free.add(y)
            else: nfill += 1
            y += 1
    verify(S, edges, list(Z)+gaps, list(range(S)), S, list(Z)+gaps,
           lambda r: 2+r/step+40*step*r/rho)
    return dict(feeders=len(sizes), gaps=len(gaps), fillers=nfill, offers=sum(u < S/5 for u in free))

def route_B(S, g, L, step, rng):
    sizes, tot = [], 0
    while tot < S: sizes.append(g//2*rng.choice([1, 1, 2, 7])); tot += sizes[-1]
    F, Z = sites(len(sizes), step, 1, rng)
    edges = [(0, 1), (0, 0), (2, 0)]
    ends = []; t = 2
    for c in sizes: t += c; ends.append(t)
    p = lambda y: F[bisect.bisect_right(ends, y)]
    lab = set(Z) | {0, 2}; v = {0: 1}; spare = {}; gl = []; xs = []; fresh = {}
    nfill = 0; right = [0, 1]
    for y in range(2, S-1):
        if y-1 in ends[:-1] or y in ends[:-1]:
            if y in ends[:-1]:
                r = bisect.bisect_right(ends, y)
                for h in range(y+F[r-1], min(y+F[r], S)):
                    for i in list(spare):
                        u = v[i]
                        if 2*u <= y and h-u not in lab and all(abs(h-u-q) >= L for q in gl): break
                    else: raise SystemExit('B: no centre for a gap')
                    del spare[i]; lab.add(h-u); gl.append(h-u); edges.append((h-u, u))
        i = y//L
        if y % L == 0 and i >= 1:
            j = 3*i//4
            cand = [w for w in range(y, y+L//4) if w+p(w)-v[j] not in lab]
            w = rng.choice(cand)
            if w+p(w) < S: fresh[w] = i
        right.append(y)
        if y+p(y) >= S: nfill += 1; continue
        if y in fresh:
            i = fresh[y]; j = 3*i//4; v[i] = y
            x = y+p(y)-v[j]; assert x not in lab
            lab.add(x); xs.append(x); edges.append((x, v[j]))
            if i % 3: spare[i] = 1
        else: edges.append((p(y), y))
    # a place below S in the last jump
    top = max(a+b for a, b in edges)
    assert top == S-1 or nfill, (top, S)
    left = list(Z)+[0, 2]+xs+gl
    verify(S, edges, left, right, S-1, left, lambda r: 4+5*r/L+2*10*step*2*2*r/g)
    return dict(feeders=len(sizes), gaps=len(gl), fresh=len(xs), fillers=nfill,
                offers=sum(v[i] < S/5 for i in spare))

def route_D(t, l, Lam, rng):
    """t paths of l nodes, 64*Lam spare places at left offsets below l/40 on each"""
    lam = l//2; B = 64*Lam
    spare = [[j*lam+o for o in sorted(rng.sample(range(l//40), B))] for j in range(t)]
    occ = set(); inner = []; edges = []; used = set(); right = []
    def pay(h):
        for j in range(t):
            for u in spare[j]:
                if 4*u > h: raise SystemExit('D: no branch node')
                if u in used: continue
                q = h-u; k = bisect.bisect_left(inner, q)
                if (k < len(inner) and inner[k]-q < Lam) or (k and q-inner[k-1] < Lam): continue
                assert q > y
                used.add(u); inner.insert(k, q); occ.add(q); edges.append((u, q)); right.append(q); return
    x = y = 0
    while True:
        if y in occ: pay(x+y); y += 1; continue
        edges.append((x, y)); right.append(y)
        if x == lam*t-1: break
        if (x+1) % lam: edges.append((x+1, y))
        else: pay(x+1+y)
        x += 1; y += 1
    X, Y = lam*t, y; S = X+Y
    assert sorted(a+b for a, b in edges) == list(range(S))
    assert len(right) == len(set(right)) and set(range(Y)) <= set(right)
    assert len(inner) <= 4*S/l+1
    return dict(S=S, separate=len(inner), inner_now=sum(q > Y for q in inner),
                offers=sum(u < S/5 and u not in used for s in spare for u in s))

if __name__ == '__main__':
    for seed in range(6):
        rng = random.Random(seed)
        print('A', route_A(60000, 4000, 10, rng))
        print('B', route_B(3000000, 1200000, 64, 128, rng))
        print('D', route_D(12, 40*64*2*2, 2, rng))
