# Reader B, Theorem N, section 5 from end to end for a tree GIVEN FIRST, with trades, and with exceptions (also on the path that holds i).
# The tree: v with three legs of prescribed lengths; v gets 0. All four principal nodes are in the outer opening (k=5, p=9, v=3, a=1), the
# special edge e-i leads from the leg c to the inner opening, which holds no principal node and grows by the rounds of section 5.1.
# Passes: the four of Lemma 2 of Theorem L with its table (keep; exchange with trade); the last pass is chosen so that every end
# arrives where its partner is (the theorem takes the inverse of the first one there, and a permutation in passes of its own). Needs ortools. One thread.
import random, sys
from itertools import product
from ortools.sat.python import cp_model as cp
k, p, v, a = 5, 9, 3, 1; PI = 4                         # the four passes of Lemma 2; the last one also carries out the last permutation
LINE = {'keep': ('01346', '12457', '20538'), 'trade': ('027', '1031556', '23448')}
rnd = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1)
def solve(m, t):
    s = cp.CpSolver(); s.parameters.num_workers = 1; s.parameters.max_time_in_seconds = t; s.parameters.random_seed = rnd.randrange(10**6)
    return s if s.Solve(m) in (cp.OPTIMAL, cp.FEASIBLE) else None
def nb(E):
    A = {}
    for x, y in E: A.setdefault(x, []).append(y); A.setdefault(y, []).append(x)
    return A
def comps(nodes, E):
    A = nb(E); seen = set(); out = []
    for n in nodes:
        if n in seen: continue
        st = [n]; seen.add(n); c = set()
        while st:
            q = st.pop(); c.add(q)
            for r in A.get(q, []):
                if r not in seen: seen.add(r); st.append(r)
        out.append(c)
    return out
def forest(deg, M, paid, exc, groups):
    """edges between the lists with the sums 0..M-1 except those paid; exceptions added; forest; no component holds two of the groups"""
    d = dict(deg)
    for e in exc:
        for q in e: d[q] -= 1
    X = sorted(q[1] for q in deg if q[0] == 'x'); Y = sorted(q[1] for q in deg if q[0] == 'y')
    m = cp.CpModel(); z = {(i, j): m.NewBoolVar('') for i in X for j in Y if i+j < M and i+j not in paid}
    for i in X: m.Add(sum(z[i, j] for j in Y if (i, j) in z) == d['x', i])
    for j in Y: m.Add(sum(z[i, j] for i in X if (i, j) in z) == d['y', j])
    for s in range(M):
        if s not in paid: m.AddExactlyOne([z[i, s-i] for i in X if (i, s-i) in z])
    for _ in range(80):
        s = solve(m, 60)
        if not s: return None
        E = [(('x', i), ('y', j)) for (i, j), b in z.items() if s.Value(b)]+list(exc); bad = 0
        for c in comps(list(deg), E):
            ed = [e for e in E if e[0] in c]
            if len(ed) >= len(c) or sum(any(q in c for q in G) for G in groups) > 1:
                bad = 1; m.AddBoolOr([z[e[0][1], e[1][1]].Not() for e in ed if e not in exc])
        if not bad: return E
    return None
def outer():
    """v on place 0 of X with three edges; the solver puts the three leaves, so that (I4') comes out as a consequence and is tested"""
    while 1:
        V = rnd.randint(52, 60); ys = V+p*(PI+1); D = rnd.choice([-1, -1, 0, 1, 2]); U = V+k-1+D; M = U+V-k
        if M-1-ys < 1: continue
        e = ('x', rnd.randint(1, min(10, M-1-ys))); s0 = e[1]+ys
        m = cp.CpModel(); z = {(i, j): m.NewBoolVar('') for i in range(U) for j in range(V) if i+j < M and i+j != s0}
        leaf = {q: m.NewBoolVar('') for q in [('x', i) for i in range(1, U-p)]+[('y', j) for j in range(V)] if q != e}; m.Add(sum(leaf.values()) == 3)
        deg = lambda q: 3 if q == ('x', 0) else 1 if q == e or (q[0] == 'x' and q[1] >= U-p) else 2-leaf[q]
        for i in range(U): m.Add(sum(z[i, j] for j in range(V) if (i, j) in z) == deg(('x', i)))
        for j in range(V): m.Add(sum(z[i, j] for i in range(U) if (i, j) in z) == deg(('y', j)))
        for q in range(M):
            if q != s0: m.AddExactlyOne([z[i, q-i] for i in range(U) if (i, q-i) in z])
        s = solve(m, 30)
        if not s: continue
        E = [(('x', i), ('y', j)) for (i, j), b in z.items() if s.Value(b)]; lv = [q for q in leaf if s.Value(leaf[q])]
        E = shuffle(E, [('x', i) for i in range(U)]+[('y', j) for j in range(V)], lv, e)
        if not E: continue
        assert sum(q[1] for q in lv)-ys == k*(k-1)+D*(D-1)//2                # (I4')
        A = nb(E); lv.sort(key=lambda q: walk(A, q, A[q][0])[0] == e); return U, V, E, lv, e, ys
def shuffle(E, nodes, lv, e):
    """random exchanges of ends among three edges that keep the three sums, until there is no cycle and every piece is alone"""
    E = [(x[1], y[1]) for x, y in E]; S = set(E); at = {}
    for n_, (x, y) in enumerate(E): at.setdefault(y, set()).add(n_)
    for step in range(400000):
        n1, n3 = rnd.randrange(len(E)), rnd.randrange(len(E)); (x1, y1), (x3, y3) = E[n1], E[n3]; y2 = x3+y3-x1
        if n1 == n3 or y2 not in at: continue
        n2 = rnd.choice(sorted(at[y2])); x2 = E[n2][0]
        if n2 in (n1, n3) or x2+y3 != x1+y1: continue
        new = [(x1, y2), (x2, y3), (x3, y1)]; old = [E[n1], E[n2], E[n3]]
        if len(set(new)) < 3 or any(q in S and q not in old for q in new): continue
        S -= set(old); S |= set(new)
        for n_, q in zip((n1, n2, n3), old): at[q[1]].discard(n_)
        for n_, q in zip((n1, n2, n3), new): E[n_] = q; at[q[1]].add(n_)
        F = [(('x', x), ('y', y)) for x, y in E]; cs = comps(nodes, F)
        if len(cs) == k+1 and all(sum(q in c for q in lv+[('x', 0)]) <= 1 and (e not in c or any(q in c for q in lv)) for c in cs): return F
    return None
def walk(A, st, nx):
    pr, cu, d = st, nx, 1
    while len(A[cu]) == 2: pr, cu = cu, [w for w in A[cu] if w != pr][0]; d += 1
    return cu, d
def inner(exc, direct=False):
    """state 3 (five places on Y) with two exceptions, C = 4; or nothing; then rounds to state k.  direct: state k itself, by the solver"""
    if exc:
        V, r = (21, 5) if direct else (5, 3); U = V+r; i, j = rnd.choice([(0, 1), (1, 0)]); ex = [(('x', i), ('x', i+1)), (('y', j), ('y', j+2))]
        deg = {('x', q): 1 if q >= U-2*r else 2 for q in range(U)}; deg.update({('y', q): 2 for q in range(V)})
        E = forest(deg, U+V-r, {0, 1}, ex, ex)
        if not E: return None
    else: U, V, r, E = 0, 0, 0, []
    while r < k:
        for q in range(2*r+1):
            y = ('y', V+(q+r) % (2*r+1)); E += [(('x', U-2*r+q), y), (('x', U+1+q), y)]
        U += 2*r+2; V += 2*r+1; r += 1
    pay = sorted(x[1]+y[1] if x[0] != y[0] else abs(x[1]-y[1])-1 for x, y in E); assert pay == list(range(U+V-k)) and k*k == V+(4 if exc else 0)
    return U, V, E
ADM = []
def rec(q):
    if len(q) == p: ADM.append(tuple(q)); return
    for y in range(p):
        if y not in q and k-1 <= y+len(q) <= 3*k-3 and y+len(q) not in [u+c for u, c in enumerate(q)]: rec(q+[y])
rec([]); ALL = set(ADM); inv = lambda q: tuple(q.index(i) for i in range(p)); assert all(inv(q) in ALL for q in ADM)
PAIR = {}
for x in ADM:
    for y in ADM: PAIR.setdefault(tuple(y[i] for i in x), (x, y))
class Side:
    def __init__(s, U, V, E): s.U, s.V, s.E = U, V, list(E); s.at = {i: i for i in range(U-p, U)}
    def loc(s, e): return s.at[e]-(s.U-p)
    def go(s, al, be):
        assert al in ALL and be in ALL
        for e, x in s.at.items():
            y = al[x-(s.U-p)]; s.E += [(('x', x), ('y', s.V+y)), (('x', s.U+be[y]), ('y', s.V+y))]; s.at[e] = s.U+be[y]
        s.U += p; s.V += p
    def trade(s, pairs, goal):                           # pairs (e, f): e gets 6 edges, f gets 10, all others 8; goal: local places at the end
        ts = list(range(v)); rnd.shuffle(ts); ts = ts[:len(pairs)]
        mid = {}
        for t in range(v):                               # where the two middle passes lead: local place -> (line, local place)
            for ln in LINE['trade' if t in ts else 'keep']: mid[int(ln[0])*v+t] = (ln, t, (int(ln[-1])-6)*v+t)
        cand = [q for q in PAIR if all(q[s.loc(e)] == t and q[s.loc(f)] == v+t for (e, f), t in zip(pairs, ts))]; rnd.shuffle(cand)
        for c in cand:
            last = [0]*p
            for e in s.at: last[mid[c[s.loc(e)]][2]] = goal[e]
            if tuple(last) in PAIR: break
        else: return False
        s.go(*PAIR[c])
        for e in s.at:
            ln, t, _ = mid[s.loc(e)]; u = (t+a) % v
            w = [('x', s.U-p+int(c_)*v+t) if q % 2 == 0 else ('y', s.V+int(c_)*v+u) for q, c_ in enumerate(ln)]
            assert w[0][1] == s.at[e]; s.E += list(zip(w, w[1:])); s.at[e] = w[-1][1]
        s.U += 2*p; s.V += 2*p; s.go(*PAIR[tuple(last)]); return True
def run(mode):
    got = None
    while not got: got = inner(mode != 'none', mode == 'on i')
    U2, V2, E2 = got; B = nb(E2); ends = [('x', q) for q in range(U2-2*k, U2)]; iv = ends[0]
    ip = {}
    for q in ends: o, d = walk(B, q, B[q][0]); ip[q] = (o, d)
    assert sum(d % 2 for o, d in ip.values()) == (4 if mode != 'none' else 0)
    odd = ip[iv][1] % 2
    if mode != 'on i': assert ip[iv][1] == 2              # i is the new end of the last round: a path of two edges, never an exception
    elif not odd: return 'retry'
    U, V, E, lv, e, ys = OUT; A = nb(E); hub = ('x', 0)
    up = [walk(A, hub, w) for w in A[hub]]; rnd.shuffle(up); dn = [walk(A, q, A[q][0]) for q in lv]; assert dn[2][0] == e
    marks = [('x', q) for q in range(U-p, U)]; used = {q for q, _ in up+dn}; oa = []
    for q in marks:
        if q not in used: o, d = walk(A, q, A[q][0]); oa.append((q, o, d)); used |= {q, o}
    ia = []; us = {iv, ip[iv][0]}
    for q in ends:
        if q not in us: o, d = ip[q]; ia.append((q, o, d)); us |= {q, o}
    assert len(oa) == 2 and len(ia) == 4
    even = [x for x in ia if x[2] % 2 == 0]; odds = [x for x in ia if x[2] % 2]; rnd.shuffle(even)
    vo = lambda d, n: d+2*PI*n; vi = lambda d, n: d+n       # value: the edges, and what the ends get
    # strings: lists of ('o' or 'i', first end, last end) from v to the leaf
    con = [[('o', None, up[q][0]), ('i',)+even[q][:2], ('o', dn[q][0], None)] for q in (0, 1)]; val = [vo(up[q][1], 1)+vi(even[q][2], 2)+vo(dn[q][1], 1) for q in (0, 1)]
    con.append([('o', None, up[2][0]), ('i', ip[iv][0], iv)]); val.append(vo(up[2][1], 1)+vi(ip[iv][1], 2)+dn[2][1]); rest = even[2:]
    packs = []
    if odd: o = oa.pop(); con[2][1:1] = [('i',)+odds[0][:2], ('o',)+o[:2]]; val[2] += vi(odds[0][2], 2)+vo(o[2], 2); odds = []
    if odds: packs = [([('i',)+odds[0][:2], ('o',)+oa[0][:2], ('i',)+odds[1][:2], ('o',)+oa[1][:2]], sum(vi(x[2], 2) for x in odds)+sum(vo(x[2], 2) for x in oa))]
    else: packs = [([('i',)+x[:2], ('o',)+o[:2]], vi(x[2], 2)+vo(o[2], 2)) for x, o in zip(rest, oa)]
    assert all(x[1] % 2 == 0 for x in packs); N = U+V+2*p*PI+U2+V2-1; assert sum(val)+sum(x[1] for x in packs) == N and ys == V+p*PI+p
    w = val[:]
    for _, x in packs: w[rnd.randrange(3)] += x
    d1, d2 = rnd.choice([(d, c) for d in range(-3, 4) for c in range(-3, 4) if 2 <= abs(d)+abs(c) <= 3]); want = [w[0]+2*d1, w[1]-2*d1-2*d2, w[2]+2*d2]
    # ------------ from here on the tree (want) is given
    best = None
    for c in product(range(3), repeat=len(packs)):
        r = [want[q]-val[q]-sum(x[1] for x, g in zip(packs, c) if g == q) for q in range(3)]
        if best is None or abs(r[0])+abs(r[2]) < best[0]: best = (abs(r[0])+abs(r[2]), c, r)
    cost, c, r = best
    if not cost: return 'retry'
    assert cost <= 6 and all(x % 2 == 0 for x in r)
    for (blk, _), g in zip(packs, c): con[g][1:1] = blk
    O = Side(U, V, E); oe = [[x[1] for s_ in c_ if s_[0] == 'o' for x in s_[1:] if x] for c_ in con]; pairs = []; busy = set()
    for q, sgn in [(0, r[0])]*(abs(r[0])//2)+[(2, r[2])]*(abs(r[2])//2):       # one border each: leg q against leg 1
        f1 = [x for x in oe[q] if x not in busy]; f2_ = [x for x in oe[1] if x not in busy]
        if not f1 or not f2_: return 'retry'
        x, y = rnd.choice(f1), rnd.choice(f2_); busy |= {x, y}; pairs.append((y, x) if sgn > 0 else (x, y))
    VT = V+p*PI; goal = {}                               # inner end x sits on right place VT + (U2-1-x)
    for c_ in con:
        for s1, s2 in zip(c_, c_[1:]):
            x, y = (s1[2], s2[1]) if s1[0] == 'o' else (s2[1], s1[2]); j = U2-1-y[1]; assert 0 <= j < p; goal[x[1]] = (j-(k-1)) % p
    assert sorted(goal) == sorted(O.at) and sorted(goal.values()) == list(range(p))
    if not O.trade(pairs, goal): return 'retry'
    assert all(O.loc(x) == goal[x] for x in O.at) and O.V == VT
    num = lambda q: q[1] if q[0] == 'x' else N-q[1]
    nin = lambda q: N-(VT+U2-1-q[1]) if q[0] == 'x' else O.U+V2-1-q[1]
    ed = [(num(x), num(y)) for x, y in O.E]+[(nin(x), nin(y)) for x, y in E2]+[(O.U-p+i, N-(VT+(i+k-1) % p)) for i in range(p)]+[(num(e), N-ys)]
    assert nin(iv) == N-ys and len(ed) == N and sorted(abs(x-y) for x, y in ed) == list(range(1, N+1)) and {x for q in ed for x in q} == set(range(N+1))
    T = nb(ed); assert len(comps(list(T), ed)) == 1 and len(T[0]) == 3
    got = {}
    for x in T[0]: o, d = walk(T, 0, x); got[o] = d
    assert [got[num(q)] for q in lv] == want, (got, want)
    return N, want, len(pairs)
if __name__ == '__main__':
    print('admissible matchings for p=9:', len(ADM), '; permutations reached by one pass:', len(PAIR), flush=True)
    done = 0
    for _ in range(int(sys.argv[2]) if len(sys.argv) > 2 else 2):
        OUT = outer()
        for mode in ('none', 'elsewhere', 'on i'):
            for _ in range(3):
                while 1:
                    r = run(mode)
                    if r != 'retry': break
                done += 1; print('v on 0, legs %s as asked for, N=%d: %d trades; exceptions: %s' % (r[1], r[0], r[2], mode), flush=True)
    print('join_trades.py:', done, 'given trees labelled: pass')
