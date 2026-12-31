"""Whole trees, with branch nodes in both parts and stretches with 2, 1 and 0 ends in the first part.
python3 whole.py w u nbranch maxdegree R/V seed outdir   -> writes outdir/tree.txt, lo.bin, hi.bin; final.cpp checks them."""
import sys, os
import numpy as np
from collections import defaultdict
from sorting import P, Kof, stages, parity
from rows import Part, copies, grow, branch, pair, two, lg, plain

class Stop(Exception): pass
STOPS = defaultdict(int); NEAR = float(os.environ.get('NEAR', .5))
UP = [(0, 4), (0, 5), (3, 3), (3, 7), (4, 8), (5, 6), (6, 1), (7, 2), (8, 0)]        # here - above
DN = [(1, 3), (1, 4), (2, 5), (2, 7), (4, 8), (5, 6), (6, 0), (7, 1), (8, 2)]        # here - below

def shape(B, md, rng):
    """random tree with B branch nodes, degrees 3..md: list of stretches (a, b), degrees"""
    deg = [3+int(rng.integers(md-2)) if rng.random() < .35 else 3 for _ in range(B)]; free = deg[:]; E = []
    for v in range(1, B):
        c = [x for x in range(v) if free[x] > 0]; x = int(rng.choice(c)); E.append((x, v)); free[x] -= 1; free[v] -= 1
        if v < B-1 and sum(free[:v+1]) == 0: raise Stop('shape')
    n = B
    for v in range(B):
        for _ in range(free[v]): E.append((v, n)); n += 1; deg.append(1)
    return E, deg

def lemma3(side, brs, lvs, deg):
    """centre, own/other leaves for each branch node (weave_B, Lemma 3), as counts by side"""
    pool = [sum(1 for l in lvs if side[l] == t) for t in (0, 1)]; z = 0 if pool[0] else 1; pool[z] -= 1
    own = {}
    for v in brs:
        t = side[v]; a = min(pool[t], deg[v]-2); b = deg[v]-2-a; pool[t] -= a; pool[1-t] -= b; assert pool[1-t] >= 0; own[v] = a
    odd = [v for v in brs if own[v] % 2]; pairs = []; centre = ('leaf', z)
    while True:
        odd = [v for v in brs if own[v] % 2]; hit = False
        for i in range(len(odd)):
            for j in range(i):
                a, b = odd[i], odd[j]
                if side[a] != side[b]: own[a] -= 1; own[b] -= 1; hit = True
                elif own[a] < deg[a]-2: own[a] += 1; own[b] -= 1; hit = True
                elif own[b] < deg[b]-2: own[b] += 1; own[a] -= 1; hit = True
                if hit: break
            if hit: break
        if not hit: break
    if len(odd) % 2:
        v = odd.pop()
        if z != side[v]: own[v] -= 1; centre = ('leaf', side[v])
        elif own[v] < deg[v]-2: own[v] += 1; centre = ('leaf', 1-side[v])
        else: centre = ('branch', v)
    pairs = [(odd[i], odd[i+1]) for i in range(0, len(odd), 2)]
    return centre, pairs, own

def digits3(n, top):
    out = []; g = top
    while g >= 1: out += [g]*(n//g); n %= g; g //= 3
    return out

def build(w, u, B, md, RV, seed, out):
    rng = np.random.default_rng(seed); k, k1 = lg(w), lg(u); K = Kof(k); V = 4*(K+3); q = (w-1)//2
    E, deg = shape(B, md, rng); m = len(E); nodes = len(deg)
    rel = rng.uniform(.8, 1.25, m); lam = (rel/rel.sum()*RV*V*w*1.0).astype(int)
    LONG = float(os.environ.get('LONG', 0)); iH = zH = vH = None                 # LONG: one pendant stretch outside the rows (section 9)
    if LONG:
        c = [i for i, (a, b) in enumerate(E) if deg[b] == 1 and deg[a] == 3]
        if not c: raise Stop('no end')
        iH = int(rng.choice(c)); vH, zH = E[iH]; lam[iH] = int(LONG*(lam.sum()-lam[iH]))
    side = [0]*nodes; skew = float(os.environ.get('SKEW', 0)); lam += (lam % 2)*(rng.random(m) < skew)   # SKEW: more nodes on one side
    lH = int(lam[iH]) if LONG else 0
    for i, (a, b) in enumerate(E): side[b] = (side[a]+int(lam[i])) % 2           # a comes before b
    # ---- supply: z2, then growing steps for the two parts
    lv = [v for v in range(nodes) if deg[v] == 1]; br = [v for v in range(nodes) if deg[v] > 1]
    z2 = int(rng.choice([v for v in lv if v != zH])); left_b, left_l = set(br)-{vH}, set(lv)-{z2, zH}; T2 = {z2}; plan = {1: [], 2: []}
    nb = defaultdict(set)
    for a, b in E: nb[a].add(b); nb[b].add(a)
    for part in (2, 1):
        for i in reversed(range(k-k1)):
            g = 3**i; opts = []
            for d in range(3, md+1):
                for t in (0, 1):
                    vs = [v for v in left_b if deg[v] == d and side[v] == t]
                    for tl in (0, 1):
                        ls = [l for l in left_l if side[l] == tl]
                        if len(vs) >= g and len(ls) >= g*(d-2): opts.append((d, t, tl, vs, ls))
            if not opts: raise Stop('supply')
            d, t, tl, vs, ls = opts[int(rng.integers(len(opts)))]
            near = lambda x: -sum(y in T2 for y in nb[x])+rng.random()*.5 if part == 2 else rng.random()
            vs = sorted(vs, key=near)[:g]
            if part == 2: T2.update(vs)
            ls = sorted(ls, key=near)[:g*(d-2)]
            left_b -= set(vs); left_l -= set(ls); plan[part].insert(0, (g, d, t, 'O' if t == tl else 'X'))
            if part == 2: T2.update(ls)
    def growing(p, part):
        for g, d, t, case in plan[part]:
            assert p.n == u*g; S, use = copies(*grow(u, d, case), g); p.special_row(S, use, t, rng)
    # ---- second part
    p2 = Part(side[z2]); p2.fan(u); assert p2.side == side[z2]; p2.run([(plain(u), u)]); growing(p2, 2); assert p2.n == w
    # ---- first part
    centre, pairs, own = lemma3(side, sorted(left_b), sorted(left_l), deg); paired = {v for x in pairs for v in x}
    cs = centre[1] if centre[0] == 'leaf' else side[centre[1]]
    if LONG:
        p1 = Part(side[zH]); turn = cs != side[vH]
        if turn and centre[0] != 'leaf': raise Stop('centre')
        p1.longstart(lH, u, turn); assert p1.closed == [(0, 1, lH)]
    else: p1 = Part(cs); p1.fan(u); turn = False
    assert p1.side == (1-cs if turn else cs)
    if turn: pass
    elif centre[0] == 'leaf': p1.run([(plain(u), u)])
    else: p1.run(branch(u, deg[centre[1]], deg[centre[1]]-1, True)[0])
    growing(p1, 1); assert p1.n == w
    kinds = defaultdict(int)
    for v in left_b:
        if v not in paired and centre != ('branch', v): kinds['b', side[v], deg[v], own[v]] += 1
    for a, b in pairs: assert side[a] == side[b]; kinds['p', side[a], min(deg[a], deg[b]), max(deg[a], deg[b])] += 1
    cop = []
    for kd, n in sorted(kinds.items()):
        for g in digits3(n, w//u):
            S, use = branch(w//g, kd[2], kd[3]) if kd[0] == 'b' else pair(w//g, kd[2], kd[3])
            p1.special_row(*copies(S, use, g), kd[1], rng); cop.append(g)
    N = int(lam.sum()); s = next(s for s in range(w) if (p1.F+p2.F+2*s-N) % w == 0); srows = 0
    for g in digits3(s, w//9): p1.special_row(*copies(*two(w//g), g), None, rng, True); srows += 1
    p1.identity(); p2.identity()
    U = p1.F+p2.F; R = (N-U)//w; assert U+R*w == N and s < w
    h = max(p1.row, p2.row); alen = max(p1.length(i)+p1.length(p1.mate[i]) for i in p1.arcs())
    if R < 2*V: raise Stop('R small')
    # ---- identify the placed special nodes with nodes of the tree, by part, side and degree
    where = {}; pool = defaultdict(list)
    for v in set(range(nodes))-{zH, vH}: pool[(2 if v in T2 else 1), side[v], deg[v]].append(v)
    for part, p in ((1, p1), (2, p2)):
        for i, (t, d, _) in enumerate(p.special):
            where[part, i] = (zH, vH)[i] if LONG and part == 1 and i < 2 else pool[part, t, d].pop()
    assert not any(pool.values())
    # ---- strands to stretches
    st = defaultdict(list)
    for part, p in ((1, p1), (2, p2)):
        for i in p.alive:
            if p.mate[i] < 0: st[where[part, p.node[i]]].append((part, i))
    ends = []
    for i, (a, b) in enumerate(E): ends.append([st[a].pop(), st[b].pop()] if i != iH else [])
    assert not any(st.values())
    x = [sum(e[0] == 1 for e in en) if en else -1 for en in ends]
    L = lambda e: (p1 if e[0] == 1 else p2).length(e[1])
    order = [int(i) for i in rng.permutation(m) if i != iH]; M = len(order)
    arcs = [int(i) for i in rng.permutation(p1.arcs())]; caps = [int(i) for i in rng.permutation(p2.arcs())]
    A2 = lambda i: p1.length(i)+p1.length(p1.mate[i]); C2 = lambda i: p2.length(i)+p2.length(p2.mate[i])
    gA = {i: [] for i in order}; gC = {i: [] for i in order}
    for i in order:                                                # first gifts for all
        if x[i] == 2: gC[i].append(caps.pop())
        if x[i] == 0: gA[i].append(arcs.pop())
    assert len(arcs) == len(caps)
    F = Lam = 0; e = []; have = {i: (1 if x[i] == 1 else 2)*R+sum(map(L, ends[i]))+sum(map(A2, gA[i]))+sum(map(C2, gC[i])) for i in order}
    for j, i in enumerate(order):
        Lam += int(lam[i]); F += have[i]
        while arcs and (j == M-1 or Lam-F > R):
            a, c = arcs.pop(), caps.pop(); gA[i].append(a); gC[i].append(c); F += 2*R+A2(a)+C2(c)
        assert (Lam-F) % 2 == 0
        if j < M-1: e.append((Lam-F)//2)
    assert F == N-lH and not arcs and not caps
    share = {i: 2*len(gA[i])+x[i] for i in order}
    assert sum(share.values()) == w and all(2*len(gC[i])+2-x[i] == share[i] for i in order)
    # ---- where the exchange rows stand
    ex = []; last = (R-K-1)//V*V; lo_, hi_ = R//10, min(9*R//10, last-2)
    openr = lambda r: r % V >= K+3
    for tries in range(300):
        ex = []; ok = True
        for j in range(M-1):
            y = -(-R//10)*(1 if e[j] >= 0 else -1)
            for dl in (e[j]+y, -y):
                a, b = max(lo_, lo_+dl), min(hi_, hi_+dl)
                if a > b: raise Stop('no room')
                for _ in range(400):
                    r = int(rng.integers(a, b+1))
                    if ex and rng.random() < NEAR:                    # on purpose: at the height of another one, or next to it
                        r = ex[int(rng.integers(len(ex)))][0]+int(rng.integers(-1, 2))
                        if not a <= r <= b: continue
                    if openr(r) and openr(r-dl): break
                else: raise Stop('no open rows')
                ex += [(r, order[j], order[j+1]), (r-dl, order[j+1], order[j])]
        cnt = dict(share); by = defaultdict(list)                   # enough arcs in every period?
        for r, a, b in ex: by[r//V].append((r, a, b))
        for t in sorted(by):
            give = defaultdict(int)
            for r, a, b in by[t]: give[a] += 4
            if any((cnt[a]-x[a])//2 < g for a, g in give.items()) or len(by[t]) > w//9: ok = False; break
            for r, a, b in by[t]: cnt[a] -= 2; cnt[b] += 2
        if ok: break
    else: raise Stop('too few arcs')
    # ---- the long part
    owner = {}
    for i in order:
        for en in ends[i]:
            if en[0] == 1: owner[en[1]] = i
        for a in gA[i]: owner[a] = owner[p1.mate[a]] = i
    row0 = p1.row; Pw = P(k); PB = P(k-2); most = 0; same = 0; pl = [(p, int(Pw[p])) for p in range(w)]
    def stage(E2):
        return p1.stage(E2, w)
    t = 0
    while t < last:
        evs = by.get(t//V, []); g = len(evs); most = max(most, g)
        if not g:
            for _ in range(V): p1.plain(Pw)
            t += V; continue
        want = {}; tr = rng.permutation(w//9)[:g]; used = set(); plan3 = []; hs = sorted(r for r, _, _ in evs)
        same += sum(b-a <= 1 for a, b in zip(hs, hs[1:]))
        mine = defaultdict(list)
        for a in p1.arcs(): assert owner[a] == owner[p1.mate[a]]; mine[owner[a]].append(a)
        inv = np.argsort(Pw)
        for (r, a, b), T in zip(evs, tr):
            pick = [mine[a].pop(int(rng.integers(len(mine[a])))) for _ in range(4)]
            back = np.arange(w)
            blk = int(T)
            for _ in range(r-1-(t+K)): blk = int(PB[blk])
            pos = {9*int(T)+c for c in range(9)}
            # place c of the block at row r-1 comes from row t+K: walk P back
            n = (r-1-(t+K)) % 3
            for i, c in zip(pick, (4, 5, 3, 7)):
                y = 9*blk+c
                for _ in range(n): y = int(inv[y])
                assert y in pos; want[i if rng.integers(2) else p1.mate[i]] = y
            plan3.append((r, a, b, blk))
        p1.sort(want, K); assert p1.row == row0+t+K
        for r in range(t+K, t+V):                                   # the stage from row r to row r+1
            up = [z for z in plan3 if z[0] == r+1]; dn = [z for z in plan3 if z[0] == r]
            if not up and not dn: p1.plain(Pw); continue
            skip = {}; add = []
            for _, a, b, T in up: skip[T] = 1; add += [(9*T+ab, 9*int(PB[T])+he) for he, ab in UP]
            for _, a, b, T in dn:
                T1 = int(PB[T]); assert T1 not in skip; skip[T1] = 1; add += [(9*T1+he, 9*int(PB[T1])+be) for he, be in DN]
            for _, a, b, T in dn:                                   # joined: four different arcs of a
                for c in (0, 3):
                    y = 9*int(PB[T])+c; assert owner[int(p1.sid[y])] == owner[p1.two[y]] == a
            born = stage([z for z in pl if z[0]//9 not in skip]+add)
            for _, a, b, T in dn:
                y = 9*int(PB[T])+1; assert {y, y+1} <= set(born)
                for i in born[y]: owner[i] = b
                for i in born[y+1]: owner[i] = a
        t += V
    # ---- the end
    want = {}; at2 = {int(i): w-1-p for p, i in enumerate(p2.sid)}; left = defaultdict(list)
    for a in p1.arcs(): left[owner[a]].append(a)
    for i in order:
        assert len(left[i]) == len(gA[i]); A, C = left[i][:], gC[i][:]
        up = [en[1] for en in ends[i] if en[0] == 1]; dn = [en[1] for en in ends[i] if en[0] == 2]
        ab, be = [], []                                            # strands from above, from below, in the order met
        if up: ab.append(up[0])
        else: be.append(dn[0]); a = A.pop(); be0 = a; ab += [a, p1.mate[a]]
        while C:
            c = C.pop(); be += [c, p2.mate[c]]
            if A: a = A.pop(); ab += [a, p1.mate[a]]
        if len(up) == 2: ab.append(up[1])
        else: be.append(dn[-1])
        assert len(ab) == len(be) == share[i] and not A
        for a, c in zip(ab, be): want[a] = at2[c]
    pos = {int(i): p for p, i in enumerate(p1.sid)}; perm = np.empty(w, int)
    for i, p in want.items(): perm[pos[i]] = p
    if parity(perm):
        a = next(a for i in order for a in left[i]); b = p1.mate[a]; perm[[pos[a], pos[b]]] = perm[[pos[b], pos[a]]]
    for th in stages(perm, k, R-t): p1.plain(th)
    assert p1.row == row0+R
    assert p1.side == p2.side, 'the second part is on the wrong side'
    # ---- turn the second part over (Lemma T)
    o = p1.side; lo2 = np.concatenate(p2.lo).astype(np.int64); hi2 = np.concatenate(p2.hi).astype(np.int64)
    x2, y2 = (lo2, hi2) if o == 0 else (hi2, lo2)
    x2 = p1.A+p2.A+w-1-x2; y2 = p1.free[1-o]+p2.free[1-o]-1-y2
    lo = np.concatenate(p1.lo+[(x2 if o == 0 else y2).astype(np.int32)]); hi = np.concatenate(p1.hi+[(y2 if o == 0 else x2).astype(np.int32)])
    assert len(lo) == N
    lo.tofile(out+'/lo.bin'); (N-hi).astype(np.int32).tofile(out+'/hi.bin')
    with open(out+'/tree.txt', 'w') as f:
        f.write(f'{N} {nodes} {m}\n'+''.join(f'{a} {b} {int(l)}\n' for (a, b), l in zip(E, lam)))
    print(f'w={w} u={u} N={N} m={m} deg<={max(deg)} longest/shortest={lam.max()/lam.min():.2f}{' (one pendant stretch in rows of width 1)' if LONG else ''} | special nodes above/below {len(p1.special)}/{len(p2.special)}'
          f' (branch {sum(d>1 for _,d,_ in p1.special)}/{sum(d>1 for _,d,_ in p2.special)}) growing {plan[1]} / {plan[2]} copies in later rows {cop} centre {centre[0]}{' (turned to the other side)' if turn else ''} pairs {len(pairs)}'
          f' | s={s} in {srows} rows, height {p1.row-R-lH}/{p2.row}, longest arc {alen}, R={R} | stretches with 2,1,0 ends above {x.count(2)},{x.count(1)},{x.count(0)};'
          f' shares {min(share.values())}-{max(share.values())}; {len(ex)} exchange rows, up to {most} in a period, {same} neighbours at distance 0 or 1 | seeds given up before: {dict(STOPS)}', flush=True)

if __name__ == '__main__':
    a = sys.argv; w, u, B, md = map(int, a[1:5]); RV = float(a[5]); seed = int(a[6])
    while True:
        try: build(w, u, B, md, RV, seed, a[7]); break
        except Stop as e: STOPS[str(e)] += 1; seed += 1000
