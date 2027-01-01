"""Theorem 15 of unequal_B.md: whole trees.  First part: fan of width u, growing steps, special rows.  Second part: ONE row of w numbers
whose strands are joined in pairs by the q shortest lengths (Skolem), then its special rows, turned over.  Nothing is corrected afterwards.
python3 whole_skolem.py w u branchnodes maxdegree R/V kind seed outdir    kind: Y (all leaves at long legs, all inner stretches short) | M (mixed, cut inside)
Rows, sortings, the supply and Lemma 3 come from check_below_root_B (rows.py, sorting.py, whole.py) and src/blurred/unequal.py; the end check final_graceful.cpp is new."""
import sys, os
here = os.path.dirname(os.path.abspath(__file__))
for d in ('../../../src/blurred', '../check_below_root_B'): sys.path.insert(0, os.path.join(here, d))
import numpy as np
from collections import defaultdict
from sorting import P, Kof, stages, parity
from rows import copies, branch, two, lg, plain
from whole import UP, DN, shape, digits3, Stop
from unequal import Beg, begin
from skolem import skolem

def second(degs, w, rng):
    """leaves on side 1, branch nodes on side 0, whatever the tree says; own places 0..q-1 stay open (they are the lengths 1..q)"""
    q = (w-1)//2; p = Beg(1); p.free = [0, w]; p.A = 0; p.n = w; p.F = q; p.sid = np.full(w, -1); p.pairs = [(a-1, b-1) for a, b in skolem(q)]
    for a, b in p.pairs: i = p.new(1); j = p.new(0, i); p.mate[i] = j; p.sid[a] = i; p.sid[b] = j
    p.stage(plain(w), w)                                            # position 2q is the leaf z
    for d in sorted(set(degs)):
        for g in digits3(degs.count(d), w//81): p.special_row(*copies(*branch(w//g, d, 0), g), 0, rng, True)
    return p

def build(w, u, B, md, RV, kind, seed, out):
    rng = np.random.default_rng(seed); k = lg(w); K = Kof(k); V = 4*(K+3); q = (w-1)//2
    E, deg = shape(B, md, rng); m = len(E); nodes = len(deg); nb = defaultdict(list)
    for i, (a, b) in enumerate(E): nb[a].append((b, i)); nb[b].append((a, i))
    def beyond(i):
        a, b = E[i]; S = {b}; st = [b]
        while st:
            x = st.pop()
            for y, j in nb[x]:
                if j != i and y not in S: S.add(y); st.append(y)
        return S
    legs = [i for i in range(m) if deg[E[i][1]] == 1]; inner = [i for i in range(m) if deg[E[i][1]] > 1]; Rg = RV*V; lam = np.zeros(m, int)
    if kind == 'Y': H = int(rng.choice(legs)); sh = inner
    else:
        c = [i for i in inner if 2 <= sum(deg[v] > 1 for v in beyond(i)) <= B//3] or [None]
        if c[0] is None: raise Stop('no cut')
        H = int(rng.choice(c)); sh = [int(i) for i in rng.permutation([i for i in range(m) if i != H])[:m//2]]
    for i in sh: lam[i] = int(np.exp(rng.uniform(np.log(LOW*V), np.log(HIGH*Rg))))
    lo = [i for i in range(m) if i not in sh]; rel = rng.uniform(.9, 1.1, len(lo)) if kind == 'Y' else rng.uniform(.6, 1.6, len(lo)); lam[lo] = (rel/rel.sum()*(Rg*w-lam.sum())).astype(int)
    side = [0]*nodes
    for i, (a, b) in enumerate(E): side[b] = (side[a]+int(lam[i])) % 2
    T2 = beyond(H); T1 = set(range(nodes))-T2; N = int(lam.sum())
    p1 = begin(sorted(T1), deg, side, 'B', w, u, md, rng); p2 = second([deg[v] for v in T2 if deg[v] > 1], w, rng)
    s = next(s for s in range(w) if (p1.F+p2.F+2*s-N) % w == 0)
    for g in digits3(s, w//9): p1.special_row(*copies(*two(w//g), g), None, rng, True)
    p1.identity(); R = (N-p1.F-p2.F)//w; h1, h2 = p1.row, p2.row
    if R < 8*V: raise Stop('R small')
    flip = (p1.side+R) % 2 != p2.side; s0 = 1
    if flip: p2.side ^= 1; p2.free.reverse(); p2.lo, p2.hi = p2.hi, p2.lo; s0 = 0
    where = {}; pool = defaultdict(list)
    for v in T1: pool[1, side[v], deg[v]].append(v)
    for v in T2: pool[2, deg[v]].append(v)
    st = defaultdict(list)
    for part, p in ((1, p1), (2, p2)):
        for i, (t, d, _) in enumerate(p.special): where[part, i] = pool[(1, t, d) if part == 1 else (2, d)].pop()
        for i in p.alive:
            if p.mate[i] < 0: st[where[part, p.node[i]]].append((part, i))
    assert not any(pool.values())
    ends = [[st[a].pop(), st[b].pop()] for a, b in E]; x = [sum(e[0] == 1 for e in en) for en in ends]; assert x[H] == 1
    L = lambda e: (p1 if e[0] == 1 else p2).length(e[1])
    A2 = lambda i: p1.length(i)+p1.length(p1.mate[i]); C2 = lambda i: p2.length(i)+p2.length(p2.mate[i])
    arcs = [int(i) for i in rng.permutation(p1.arcs())]; caps = [int(i) for i in rng.permutation(p2.arcs())]
    assert all(A2(a) % 2 == 0 for a in arcs) and all(C2(c) % 2 == 1 for c in caps)
    short = [i for i in range(m) if i != H and lam[i] < SHORT*R]; longs = [int(i) for i in rng.permutation([i for i in range(m) if i not in short])]
    lender = {}; cap_ = {l: max(1, lam[l]/R/14) for l in longs}
    for i in short: l = max(longs, key=lambda l: cap_[l]+rng.random()*.1); cap_[l] -= 1; lender[i] = l
    gA = defaultdict(list); gC = defaultdict(list); low = {}; M = {}; tot = defaultdict(int); pp = {}
    for i in short:
        mu = lam[i]/2; l = lender[i]; up = x[i] == 2; c = sum(map(L, ends[i])); odd = int(lam[i]-c) % 2      # number of caps, mod 2
        assert not (up and odd)
        z = [n for n in range(odd, 200, 2) if (n if up else n+1) >= 1 and (n if up else n+1) <= mu/R-.25]
        low[i] = not z; n = max(z) if z else odd; pp[i] = n if up else n+1
        for _ in range(n): gC[i].append(caps.pop())
        if low[i]:
            if up: gC[l].append(caps.pop())
            else: gA[l] += [arcs.pop() for _ in range(n+1)]
        else: gA[i] = [arcs.pop() for _ in range(n-1 if up else n+1)]
        c += sum(map(A2, gA[i]))+sum(map(C2, gC[i])); assert (lam[i]-c) % 2 == 0; M[i] = int(lam[i]-c)//2
        if M[i] < 6*V and low[i]: raise Stop('stretch too short here')
        tot[l] += c+R*(2*len(gA[i])+x[i])
    for l in longs:
        if x[l] == 2: gC[l].append(caps.pop())
        if x[l] == 0: gA[l].append(arcs.pop())
        tot[l] += sum(map(L, ends[l]))+(x[l]+2*len(gA[l]))*R+sum(map(A2, gA[l]))+sum(map(C2, gC[l]))
    assert len(arcs) == len(caps); F = Lam = 0; e = []; lens = {l: int(lam[l])+sum(int(lam[i]) for i in short if lender[i] == l) for l in longs}
    for j, l in enumerate(longs):
        Lam += lens[l]; F += tot[l]; lst = j == len(longs)-1
        def give(n):
            global_ = 0
            for _ in range(n): a, c = arcs.pop(), caps.pop(); gA[l].append(a); gC[l].append(c); global_ += 2*R+A2(a)+C2(c)
            return global_
        if lst: F += give(len(arcs))
        else:
            if (Lam-F) % 2: F += give(1)
            while Lam-F > 2*R and len(arcs) >= 2: F += give(2)
            assert (Lam-F) % 2 == 0; e.append((Lam-F)//2)
            if abs(e[-1]) > 1.1*R: raise Stop('gifts')
    assert F == N and not arcs and not caps
    last = (R-K-1)//V*V; openr = lambda r: V < r <= last-2 and r % V >= K+3
    def draw(f):
        for _ in range(3000):
            r = f()
            if r is not None and all(openr(y) for y in r): return r
        raise Stop('no open rows')
    def rows_of(i):
        up, mm, lw = x[i] == 2, M[i], low[i]; lent = lw and not up and len(gC[i]) == 1     # lent: one interval begins at row R, with the cap
        def f():
            if lw: r = mm-int(rng.integers(mm//10, mm//4)) if mm <= .75*R else int(rng.integers(int(.45*R), int(.6*R))); rest = mm-r; top = r-V
            else: r = None; rest = mm-pp[i]*R; top = R-2*V
            n = max(1, -(-rest//int(.38*R))); d = [rest//n]*n; d[0] += rest-sum(d)
            if n > 1: y = int(rng.integers(-V//2, V//2)); d[0] += y; d[1] -= y
            z = []
            for j, y in enumerate(d):
                if j == 0 and lent:
                    if y > top: return None
                    z.append((0, y)); continue
                if top-y <= V or y < V: return None
                a = int(rng.integers(V, top-y)); z.append((a, a+y))
            fl = [q for ab in z for q in ab if q]+([r] if r is not None else []); real = [q if up else R-q for q in fl]
            return (z, r, real) if len({q//V for q in real}) == len(real) else None
        for _ in range(5000):
            o = f()
            if o and all(map(openr, o[2])): break
        else: raise Stop('no open rows for a short stretch')
        z, r, _ = o; l = lender[i]; ev = []; beg = lambda row: ev.append((row, (l, 'aa'), (l, 'aa'), (i, l)))
        for a, b in z:
            if up: beg(a); ev.append((b, (i, 'ea'), (l, 'aa'), (l, l)))
            else:
                beg(R-b)
                if a: ev.append((R-a, (i, 'aa'), (l, 'aa'), (l, l)))
        if r is not None: ev.append((r, (i, 'ee'), (l, 'aa'), (l, l))) if up else beg(R-r)
        return ev
    def plan():
        ev = []
        for j in range(len(longs)-1):
            a, b = longs[j], longs[j+1]
            for ee in ([e[j]] if abs(e[j]) <= .5*R else [e[j]//2, e[j]-e[j]//2]):
                y = -(-R//10)*(1 if ee >= 0 else -1)
                for dl in (ee+y, -y):
                    lo, hi = max(R//10, R//10+dl), min(9*R//10, 9*R//10+dl)
                    if lo > hi: raise Stop('no room')
                    r, r2 = draw(lambda: (lambda r: (r, r-dl))(int(rng.integers(lo, hi+1))))
                    ev += [(r, (a, 'aa'), (a, 'aa'), (b, a)), (r2, (b, 'aa'), (b, 'aa'), (a, b))]
        for i in short: ev += rows_of(i)
        return sorted(ev, key=lambda z: z[0])
    for _ in range(300):
        ev = plan(); cnt = {i: x[i]+2*len(gA[i]) for i in range(m)}; per = defaultdict(list); ok = True
        for z in ev: per[z[0]//V].append(z)
        for t in sorted(per):
            need = defaultdict(int)
            for z in per[t]:
                for o, ty in z[1:3]: need[o] += {'aa': 2, 'ea': 1, 'ee': 0}[ty]
            if any((cnt[o]-x[o])//2 < n for o, n in need.items()) or len(per[t]) > w//9: ok = False; break
            for z in per[t]:
                for o, _ in z[1:3]: cnt[o] -= 2
                for o in z[3]: cnt[o] += 2
        if ok: break
    else: raise Stop('too few arcs')
    # ---- the long part (as in unequal.py)
    owner = {}
    for i in range(m):
        for en in ends[i]:
            if en[0] == 1: owner[en[1]] = i
        for a in gA[i]: owner[a] = owner[p1.mate[a]] = i
    row0 = p1.row; Pw = P(k); PB = P(k-2); inv = np.argsort(Pw); pl = [(y, int(Pw[y])) for y in range(w)]; t = 0; busiest = 0
    while t < last:
        evs = per.get(t//V, []); busiest = max(busiest, len(evs))
        if not evs:
            for _ in range(V): p1.plain(Pw)
            t += V; continue
        mine = defaultdict(list); spec = defaultdict(list); want = {}; todo = []
        for a in sorted(p1.alive):
            if p1.mate[a] < 0: spec[owner[a]].append(a)
            elif p1.mate[a] > a: assert owner[a] == owner[p1.mate[a]]; mine[owner[a]].append(a)
        for z, T in zip(evs, rng.permutation(w//9)):
            r = z[0]; blk = int(T); n = r-1-(t+K); got = []
            for o, ty in z[1:3]:
                g = []
                if ty == 'ee': g = spec[o][:]; assert len(g) == 2
                if ty == 'ea': g = [spec[o][int(rng.integers(2))]]
                while len(g) < 2: g.append(mine[o].pop(int(rng.integers(len(mine[o])))))
                got += g
            for _ in range(n): blk = int(PB[blk])
            for i, c in zip(got, (4, 5, 3, 7)):
                y = 9*blk+c
                for _ in range(n % 3): y = int(inv[y])
                want[i] = y
            todo.append((r, z, blk))
        p1.sort(want, K)
        for r in range(t+K, t+V):
            up = [o for o in todo if o[0] == r+1]; dn = [o for o in todo if o[0] == r]
            if not up and not dn: p1.plain(Pw); continue
            skip = set(); add = []
            for _, z, T in up: assert T not in skip; skip.add(T); add += [(9*T+ab, 9*int(PB[T])+he) for he, ab in UP]
            for _, z, T in dn:
                Tn = int(PB[T]); assert Tn not in skip; skip.add(Tn); add += [(9*Tn+he, 9*int(PB[Tn])+be) for he, be in DN]
                for c, (o, _) in zip((0, 3), z[1:3]): assert owner[int(p1.sid[9*Tn+c])] == owner[p1.two[9*Tn+c]] == o
            born = p1.stage([o for o in pl if o[0]//9 not in skip]+add, w)
            for _, z, T in dn:
                for c, o in zip((1, 2), z[3]):
                    for i in born[9*int(PB[T])+c]: owner[i] = o
        t += V
    # ---- the end
    want = {}; at2 = {int(i): w-1-y for y, i in enumerate(p2.sid)}; left = defaultdict(list); sp = defaultdict(list)
    for a in p1.alive:
        if p1.mate[a] < 0: sp[owner[a]].append(a)
        elif p1.mate[a] > a: left[owner[a]].append(a)
    done = {frozenset((where[1, a], where[1, b])): l for a, b, l in p1.closed}
    for i in range(m):
        if frozenset(E[i]) in done: assert done[frozenset(E[i])] == lam[i] and low[i] and x[i] == 2 and not left[i] and not sp[i]; continue
        A, C = left[i][:], gC[i][:]; up = sp[i]; dn = [en[1] for en in ends[i] if en[0] == 2]; ab, be = [], []; assert len(up) == x[i]
        if up: ab.append(up[0])
        else: be.append(dn[0]); a = A.pop(); ab += [a, p1.mate[a]]
        while C:
            c = C.pop(); be += [c, p2.mate[c]]
            if A: a = A.pop(); ab += [a, p1.mate[a]]
        if len(up) == 2: ab.append(up[1])
        else: be.append(dn[-1])
        assert len(ab) == len(be) and not A
        for a, c in zip(ab, be): want[a] = at2[c]
    pos = {int(i): y for y, i in enumerate(p1.sid)}; perm = np.full(w, -1)
    for i, y in want.items(): perm[pos[i]] = y
    assert sorted(perm) == list(range(w))
    if parity(perm): a = next(a for i in left for a in left[i]); b = p1.mate[a]; perm[[pos[a], pos[b]]] = perm[[pos[b], pos[a]]]
    for th in stages(perm, k, R-t): p1.plain(th)
    assert p1.row == row0+R and p1.side == p2.side
    o = p1.side; lo2 = np.concatenate(p2.lo).astype(np.int64); hi2 = np.concatenate(p2.hi).astype(np.int64); cx = p1.A+p2.A+w-1; cy = p1.free[1-o]+p2.free[1-o]-1
    x2, y2 = (lo2, hi2) if o == 0 else (hi2, lo2); x2 = cx-x2; y2 = cy-y2
    lo = np.concatenate(p1.lo+[(x2 if o == 0 else y2).astype(np.int32)]); hi = N-np.concatenate(p1.hi+[(y2 if o == 0 else x2).astype(np.int32)])
    sk = np.array(p2.pairs); sk = (cx if s0 == o else cy)-sk; sk = N-sk if s0 == 1 else sk                 # the q short edges, both ends on side s0
    lo = np.concatenate([lo, sk[:, 0]]).astype(np.int32); hi = np.concatenate([hi, sk[:, 1]]).astype(np.int32)
    assert len(lo) == N; lo.tofile(out+'/lo.bin'); hi.tofile(out+'/hi.bin')
    with open(out+'/tree.txt', 'w') as f: f.write(f'{N} {nodes} {m}\n'+''.join(f'{a} {b} {int(l)}\n' for (a, b), l in zip(E, lam)))
    ty = lambda i: ('above' if x[i] == 2 else 'below')+(' early' if low[i] else f' p={pp[i]}')+(f', {len(gC[i])} caps' if gC[i] else '')
    print(f'{kind} w={w} u={u} N={N} m={m} deg<={max(deg)} shortest {lam.min()} longest {lam.max()} branch nodes above/below {sum(d>1 for _,d,_ in p1.special)}/{sum(d>1 for _,d,_ in p2.special)}'
          f' growing {p1.plan} heights {h1}/{h2} R={R} side of second part {"turned" if flip else "as laid"} | short (units of R): '
          +', '.join(f'{lam[i]/R:.2f} {ty(i)}' for i in sorted(short, key=lambda i: lam[i]))+f' | {len(ev)} exchange rows, up to {busiest} in a period | given up before: {dict(STOPS)}', flush=True)
STOPS = defaultdict(int); LOW = float(os.environ.get('LOW', 16)); HIGH = float(os.environ.get('HIGH', 1.5)); SHORT = float(os.environ.get('SHORT', 6))
if __name__ == '__main__':
    a = sys.argv; seed = int(a[7])
    while True:
        try: build(*map(int, a[1:5]), float(a[5]), a[6], seed, a[8]); break
        except Stop as e: STOPS[str(e)] += 1; seed += 1000
