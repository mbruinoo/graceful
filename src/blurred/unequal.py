"""UNEQUAL.md: whole trees with very unequal stretches, by the proof of Theorem 13, case (A) (wide fan) or (B) (growing steps):
one long stretch is cut; short stretches live on few strands and borrow from long ones.
python3 unequal.py A|B w u branchnodes maxdegree R/V shorts seed outdir ; final check: notes/proofs/check_below_root_B/final.cpp"""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'notes', 'proofs', 'check_below_root_B'))
import numpy as np
from collections import defaultdict
from sorting import P, Kof, stages, parity
from rows import Part, copies, grow, branch, pair, two, lg, plain
from whole import UP, DN, shape, lemma3, digits3, Stop

class Beg(Part):
    """as Part, but a strand of a special piece may be joined to an arc, or to another special piece (a stretch is finished)"""
    def stage(s, E, n2):
        joins = {x: (int(s.sid[x]), j) for x, j in s.two.items()}
        sp = {x: ij for x, ij in joins.items() if s.mate[ij[0]] < 0 or s.mate[ij[1]] < 0}
        for x, (i, j) in sp.items():
            if s.mate[i] < 0 and s.mate[j] < 0:
                assert s.node[i] != s.node[j]; s.closed.append((s.node[i], s.node[j], s.length(i)+s.length(j)))
            else:
                if s.mate[i] >= 0: i, j = j, i
                a = s.mate[j]; s.base[a] += s.length(i)+s.length(j); s.mate[a] = -1; s.node[a] = s.node[i]
            s.alive -= {i, j}
        # the joined pairs just handled: hide them from the general rule, which would refuse them
        s.skip = set(sp)
        return s.general(E, n2)
    def general(s, E, n2):
        sums = sorted(x+y for x, y in E); D = s.F-s.A-s.free[1-s.side]; assert sums == list(range(D, D+len(E))), 'a gap'
        more = max(x for x, y in E)+1-s.n
        if more > 0: s.sid = np.append(s.sid, [-1]*more); s.n += more; s.free[s.side] += more
        down = [[] for _ in range(s.n)]; born = {}; t = np.full(n2, -1); two_ = {}
        for x, y in E: down[x].append(y)
        def put(y, i):
            if t[y] < 0: t[y] = i
            else: assert y not in two_; two_[y] = i
        for x in range(s.n):
            i = int(s.sid[x]); dn = down[x]
            if x in s.two:
                assert not dn
                if x in s.skip: continue
                j = s.two[x]; a, b = s.mate[i], s.mate[j]; assert a >= 0 and b >= 0 and a != j, 'cycle'
                s.base[a] += s.length(i)+s.length(j); s.mate[a] = b; s.mate[b] = a; s.alive -= {i, j}
            elif i < 0 and len(dn) == 2:
                a = s.new(0); b = s.new(0, a); s.mate[a] = b; born[x] = (a, b); put(dn[0], a); put(dn[1], b)
            elif i >= 0 and len(dn) == 1: put(dn[0], i)
            else:
                v = len(s.special); s.special.append((s.side, len(dn)+(i >= 0), s.A+x)); assert len(dn)+(i >= 0) not in (0, 2)
                if i >= 0:
                    a = s.mate[i]; assert a >= 0, 'two special nodes in one piece'
                    s.base[a] += s.length(i); s.mate[a] = -1; s.node[a] = v; s.alive.discard(i)
                for y in dn: put(y, s.new(0, -1, v))
        s.sid, s.two = t, two_
        s.record(np.array([x for x, y in E]), np.array([y for x, y in E]), n2); return born
    def refresh(s, rng):
        """one exchange in every block at once: fresh arcs after a wide fan"""
        w = s.n; k = lg(w); PB = P(k-2); a = s.arcs(); need = [9*T+c for T in range(w//9) for c in (4, 5, 3, 7)]
        a = [a[i] for i in rng.permutation(len(a))]; assert len(a) >= len(need)
        s.sort(dict(zip(a, need)), Kof(k))
        s.stage([(9*T+ab, 9*int(PB[T])+he) for T in range(w//9) for he, ab in UP], w)
        s.stage([(9*T+he, 9*int(PB[T])+be) for T in range(w//9) for he, be in DN], w)

def supply(brs, lvs, deg, side, w, u, md, rng):
    b, l, plan = set(brs), set(lvs), []
    for i in range(lg(w)-lg(u)):
        g = 3**i; o = []
        for d in range(3, md+1):
            for t in (0, 1):
                vs = [v for v in b if deg[v] == d and side[v] == t]
                for tl in (0, 1):
                    ls = [x for x in l if side[x] == tl]
                    if len(vs) >= g and len(ls) >= g*(d-2)+(len(l) == g*(d-2)): o.append((d, t, tl, vs, ls))
        if not o: raise Stop('supply')
        d, t, tl, vs, ls = o[int(rng.integers(len(o)))]; b -= set(vs[:g]); l -= set(ls[:g*(d-2)]); plan.append((g, d, t, 'O' if t == tl else 'X'))
    return sorted(b), sorted(l), plan

def begin(nodes, deg, side, mode, w, u, md, rng):
    brs = [v for v in nodes if deg[v] > 1]; lvs = [v for v in nodes if deg[v] == 1]; plan = []
    if mode == 'B': brs, lvs, plan = supply(brs, lvs, deg, side, w, u, md, rng)
    centre, pairs, own = lemma3(side, brs, lvs, deg); paired = {v for x in pairs for v in x}
    cs = centre[1] if centre[0] == 'leaf' else side[centre[1]]; W0 = w if mode == 'A' else u
    p = Beg(cs); p.fan(W0); assert p.side == cs
    if centre[0] == 'leaf': p.run([(plain(W0), W0)])
    else: p.run(branch(W0, deg[centre[1]], deg[centre[1]]-1, True)[0])
    p.top = p.row
    if mode == 'A': p.refresh(rng)
    for g, d, t, case in plan: S, use = copies(*grow(u, d, case), g); p.special_row(S, use, t, rng, True)
    kinds = defaultdict(int)
    for v in brs:
        if v not in paired and centre != ('branch', v): kinds['b', side[v], deg[v], own[v]] += 1
    for a, b in pairs: kinds['p', side[a], min(deg[a], deg[b]), max(deg[a], deg[b])] += 1
    for kd, n in sorted(kinds.items()):
        for g in digits3(n, w//81):
            S, use = branch(w//g, kd[2], kd[3]) if kd[0] == 'b' else pair(w//g, kd[2], kd[3]); p.special_row(*copies(S, use, g), kd[1], rng, True)
    p.plan = plan; p.what = centre[0]; return p

def build(mode, w, u, B, md, RV, nshort, seed, out):
    rng = np.random.default_rng(seed); k = lg(w); K = Kof(k); V = 4*(K+3)
    E, deg = shape(B, md, rng); m = len(E); nodes = len(deg); nb = defaultdict(list)
    for i, (a, b) in enumerate(E): nb[a].append((b, i)); nb[b].append((a, i))
    def beyond(i):
        a, b = E[i]; S = {b}; st = [b]
        while st:
            x = st.pop()
            for y, j in nb[x]:
                if j != i and y not in S: S.add(y); st.append(y)
        return S
    cand = sorted(range(m), key=lambda i: abs(2*len(beyond(i))-nodes)); H = cand[int(rng.integers(3))] if mode == 'B' else int(rng.integers(m))
    sh = [int(i) for i in rng.permutation([i for i in range(m) if i != H])[:nshort]]
    Rg = RV*V; lam = np.zeros(m, int); base = float(os.environ.get('LOW', 16))*V
    for i in sh: lam[i] = int(np.exp(rng.uniform(np.log(base), np.log(float(os.environ.get('HIGH', 5))*Rg))))
    lg_ = [i for i in range(m) if i not in sh]; rel = rng.uniform(.6, 1.6, len(lg_)); rest = Rg*w-lam.sum(); lam[lg_] = (rel/rel.sum()*rest).astype(int)
    side = [0]*nodes
    for i, (a, b) in enumerate(E): side[b] = (side[a]+int(lam[i])) % 2
    T2 = beyond(H); T1 = set(range(nodes))-T2; N = int(lam.sum())
    p1 = begin(sorted(T1), deg, side, mode, w, u, md, rng); p2 = begin(sorted(T2), deg, side, mode, w, u, md, rng)
    s = next(s for s in range(w) if (p1.F+p2.F+2*s-N) % w == 0)
    for g in digits3(s, w//9): p1.special_row(*copies(*two(w//g), g), None, rng, True)
    p1.identity(); p2.identity(); R = (N-p1.F-p2.F)//w; h1, h2 = p1.row, p2.row
    if R < 6*V: raise Stop('R small')
    where = {}; pool = defaultdict(list)
    for v in range(nodes): pool[(2 if v in T2 else 1), side[v], deg[v]].append(v)
    st = defaultdict(list)
    for part, p in ((1, p1), (2, p2)):
        for i, (t, d, _) in enumerate(p.special): where[part, i] = pool[part, t, d].pop()
        for i in p.alive:
            if p.mate[i] < 0: st[where[part, p.node[i]]].append((part, i))
    ends = [[st[a].pop(), st[b].pop()] for a, b in E]; x = [sum(e[0] == 1 for e in en) for en in ends]
    L = lambda e: (p1 if e[0] == 1 else p2).length(e[1])
    A2 = lambda i: p1.length(i)+p1.length(p1.mate[i]); C2 = lambda i: p2.length(i)+p2.length(p2.mate[i])
    arcs = p1.arcs(); caps = p2.arcs(); arcs = [int(i) for i in rng.permutation(arcs)]; caps = [int(i) for i in rng.permutation(caps)]
    # ---- short: fewer than 7R edges here (page: 200R); lenders: the others
    short = [i for i in range(m) if i != H and lam[i] < 7*R]; longs = [int(i) for i in rng.permutation([i for i in range(m) if i not in short])]
    lender = {}; cap_ = {l: max(1, lam[l]/R/14) for l in longs}
    for i in short: l = max(longs, key=lambda l: cap_[l]+rng.random()*.1); cap_[l] -= 1; lender[i] = l
    gA = defaultdict(list); gC = defaultdict(list); p = {}; M = {}; tot = defaultdict(int)
    for i in short:
        mu = lam[i]/2; p[i] = 0 if mu < 1.25*R else int(mu/R-.25); l = lender[i]; up = x[i] == 2; assert x[i] != 1
        if p[i] == 0: (gC if up else gA)[l].append((caps if up else arcs).pop())
        else:
            for _ in range(p[i]-(1 if up else 0)): gA[i].append(arcs.pop())
            for _ in range(p[i]-(0 if up else 1)): gC[i].append(caps.pop())
        c = sum(map(L, ends[i]))+sum(map(A2, gA[i]))+sum(map(C2, gC[i])); assert (lam[i]-c) % 2 == 0; M[i] = int(lam[i]-c)//2
        if M[i] < 6*V and p[i] == 0: raise Stop('stretch too short here')
        tot[l] += sum(map(L, ends[i]))+(2*R if up else 0)
        if p[i]: tot[l] += sum(map(A2, gA[i]))+sum(map(C2, gC[i]))+2*R*len(gA[i])
    for l in longs:
        if x[l] == 2: gC[l].append(caps.pop())
        if x[l] == 0: gA[l].append(arcs.pop())
        tot[l] += sum(map(L, ends[l]))+(x[l]+2*len(gA[l]))*R+sum(map(A2, gA[l]))+sum(map(C2, gC[l]))
    assert len(arcs) == len(caps); F = Lam = 0; e = []; lens = {l: int(lam[l])+sum(int(lam[i]) for i in short if lender[i] == l) for l in longs}
    for j, l in enumerate(longs):
        Lam += lens[l]; F += tot[l]
        while arcs and (j == len(longs)-1 or Lam-F > R):
            a, c = arcs.pop(), caps.pop(); gA[l].append(a); gC[l].append(c); F += 2*R+A2(a)+C2(c)
        assert (Lam-F) % 2 == 0
        if j < len(longs)-1: e.append((Lam-F)//2)
    assert F == N and not arcs and not caps
    # ---- exchange rows: (row, first pair, second pair, owners of the two new arcs); a pair is (owner, owner, 'ee'|'ea'|'aa')
    last = (R-K-1)//V*V; openr = lambda r: V < r <= last-2 and r % V >= K+3
    def draw(f):
        for _ in range(2000):
            r = f()
            if r is not None and all(openr(y) for y in r): return r
        raise Stop('no open rows')
    def plan():
        ev = []
        for j in range(len(longs)-1):
            y = -(-R//10)*(1 if e[j] >= 0 else -1); a, b = longs[j], longs[j+1]
            for dl in (e[j]+y, -y):
                lo, hi = max(R//10, R//10+dl), min(9*R//10, 9*R//10+dl)
                if lo > hi: raise Stop('no room')
                r, r2 = draw(lambda: (lambda r: (r, r-dl))(int(rng.integers(lo, hi+1))))
                ev += [(r, (a, 'aa'), (a, 'aa'), (b, a)), (r2, (b, 'aa'), (b, 'aa'), (a, b))]
        for i in short:
            l = lender[i]; up = x[i] == 2; mm = M[i]
            def f():
                if p[i] == 0 and lam[i]/2 <= .75*R: d = [int(rng.integers(mm//10, mm//5))]; r = mm-d[0]; top = r-V
                elif p[i] == 0: r = int(rng.integers(int(.45*R), int(.55*R))); d = [(mm-r)//2, mm-r-(mm-r)//2]; top = r-V
                else: rho = mm-p[i]*R; d = [rho//3, rho//3, rho-2*(rho//3)]; r = None; top = R-2*V
                if min(d) < V: return None
                z = []
                for y in d:
                    if top-y <= V: return None
                    a = int(rng.integers(V, top-y)); z += [a, a+y]
                if r is not None: z.append(r)
                z = z if up else [R-q for q in z]
                return z if len({q//V for q in z}) == len(z) else None
            z = draw(f)
            for a, b in zip(z[0:-1:2], z[1::2]) if len(z) % 2 else zip(z[0::2], z[1::2]):
                a, b = min(a, b), max(a, b)
                ev += [(a, (l, 'aa'), (l, 'aa'), (i, l)), (b, (i, 'ea' if up else 'aa'), (l, 'aa'), (l, l))]
            if len(z) % 2: ev.append((z[-1], (i, 'ee'), (l, 'aa'), (l, l)) if up else (z[-1], (l, 'aa'), (l, 'aa'), (i, l)))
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
    # ---- the long part
    owner = {}
    for i in range(m):
        for q in ends[i]:
            if q[0] == 1: owner[q[1]] = i
        for a in gA[i]: owner[a] = owner[p1.mate[a]] = i
    row0 = p1.row; Pw = P(k); PB = P(k-2); inv = np.argsort(Pw); pl = [(y, int(Pw[y])) for y in range(w)]; t = 0; busiest = 0
    while t < last:
        evs = per.get(t//V, []); busiest = max(busiest, len(evs))
        if not evs:
            for _ in range(V): p1.plain(Pw)
            t += V; continue
        mine = defaultdict(list); spec = defaultdict(list); want = {}; todo = []
        for a in p1.alive:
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
                assert y//9 == T or n; want[i] = y
            todo.append((r, z, blk))
        p1.sort(want, K)
        for r in range(t+K, t+V):
            up = [q for q in todo if q[0] == r+1]; dn = [q for q in todo if q[0] == r]
            if not up and not dn: p1.plain(Pw); continue
            skip = set(); add = []
            for _, z, T in up: assert T not in skip; skip.add(T); add += [(9*T+ab, 9*int(PB[T])+he) for he, ab in UP]
            for _, z, T in dn:
                T1 = int(PB[T]); assert T1 not in skip; skip.add(T1); add += [(9*T1+he, 9*int(PB[T1])+be) for he, be in DN]
                for c, (o, _) in zip((0, 3), z[1:3]): assert owner[int(p1.sid[9*T1+c])] == owner[p1.two[9*T1+c]] == o
            born = p1.stage([q for q in pl if q[0]//9 not in skip]+add, w)
            for _, z, T in dn:
                for c, o in zip((1, 2), z[3]):
                    for i in born[9*int(PB[T])+c]: owner[i] = o
        t += V
    # ---- the end
    want = {}; at2 = {int(i): w-1-q for q, i in enumerate(p2.sid)}; left = defaultdict(list); sp = defaultdict(list)
    for a in p1.alive:
        if p1.mate[a] < 0: sp[owner[a]].append(a)
        elif p1.mate[a] > a: left[owner[a]].append(a)
    done = {frozenset((where[1, a], where[1, b])): l for a, b, l in p1.closed}
    for i in range(m):
        if frozenset(E[i]) in done: assert done[frozenset(E[i])] == lam[i] and p[i] == 0 and x[i] == 2 and not left[i] and not sp[i]; continue
        A, C = left[i][:], gC[i][:]; up = sp[i]; dn = [q[1] for q in ends[i] if q[0] == 2]; ab, be = [], []; assert len(up) == x[i]
        if up: ab.append(up[0])
        else: be.append(dn[0]); a = A.pop(); ab += [a, p1.mate[a]]
        while C:
            c = C.pop(); be += [c, p2.mate[c]]
            if A: a = A.pop(); ab += [a, p1.mate[a]]
        if len(up) == 2: ab.append(up[1])
        else: be.append(dn[-1])
        assert len(ab) == len(be) and not A
        for a, c in zip(ab, be): want[a] = at2[c]
    pos = {int(i): q for q, i in enumerate(p1.sid)}; perm = np.full(w, -1)
    for i, q in want.items(): perm[pos[i]] = q
    assert sorted(perm) == list(range(w))
    if parity(perm):
        a = next(a for i in left for a in left[i]); b = p1.mate[a]; perm[[pos[a], pos[b]]] = perm[[pos[b], pos[a]]]
    for th in stages(perm, k, R-t): p1.plain(th)
    assert p1.row == row0+R and p1.side == p2.side
    o = p1.side; lo2 = np.concatenate(p2.lo).astype(np.int64); hi2 = np.concatenate(p2.hi).astype(np.int64)
    x2, y2 = (lo2, hi2) if o == 0 else (hi2, lo2); x2 = p1.A+p2.A+w-1-x2; y2 = p1.free[1-o]+p2.free[1-o]-1-y2
    lo = np.concatenate(p1.lo+[(x2 if o == 0 else y2).astype(np.int32)]); hi = np.concatenate(p1.hi+[(y2 if o == 0 else x2).astype(np.int32)])
    assert len(lo) == N; lo.tofile(out+'/lo.bin'); (N-hi).astype(np.int32).tofile(out+'/hi.bin')
    with open(out+'/tree.txt', 'w') as f: f.write(f'{N} {nodes} {m}\n'+''.join(f'{a} {b} {int(l)}\n' for (a, b), l in zip(E, lam)))
    ty = lambda q: ('above' if x[q] == 2 else 'below')+(' joined early' if p[q] == 0 else f' p={p[q]}')
    print(f'case {mode} w={w} N={N} m={m} deg<={max(deg)} longest/shortest={lam.max()/lam.min():.0f} shortest/sqrt(average)={lam.min()/(N/m)**.5:.0f} special above/below {len(p1.special)}/{len(p2.special)}'
          f' centres {p1.what},{p2.what} growing {p1.plan} / {p2.plan} heights {h1}/{h2} (fan {p1.top}) R={R} | short stretches (in units of R): '
          +', '.join(f'{lam[i]/R:.2f} {ty(i)}' for i in sorted(short, key=lambda i: lam[i]))+f' | {len(ev)} exchange rows, up to {busiest} in a period | given up before: {dict(STOPS)}', flush=True)
STOPS = defaultdict(int)
if __name__ == '__main__':
    a = sys.argv; seed = int(a[8])
    while True:
        try: build(a[1], *map(int, a[2:6]), float(a[6]), int(a[7]), seed, a[9]); break
        except Stop as e: STOPS[str(e)] += 1; seed += 1000
