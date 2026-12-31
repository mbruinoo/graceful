"""Rows, copies side by side, growing steps, special rows; a machine that reads every effect off the edges only.
Written for below_root_B.md from the statements in weave_B, spread_B and below_root_B."""
import numpy as np
from sorting import P, Pinv, digits, stages, parity, Kof

def lg(n):
    k = 0
    while 3**k < n: k += 1
    assert 3**k == n; return k

# ---- small rows: each returns (list of stages, positions whose strands are used); a stage = (edges, size of next row)
def plain(u): return [(p, int(P(lg(u))[p])) for p in range(u)]
def grow(u, d, case):
    q = (u-1)//2; k = lg(u); own = d-3 if case == 'O' else 0; b = 0 if case == 'O' else d-3
    Pu = P(k); E = {p: [int(Pu[p])] for p in range(u)}
    if own % 2 == 0:
        v = q; use = [q]
        for e in range(1, own//2+1):
            for x in (q-e, q+e): E[q] += E.pop(x); use.append(x)
    else:
        v = q+1; use = [q, q+1, q+2][1:]; D = digits(k); a = (D+1) % 3
        a[1] = np.where(D[0] == 1, (D[1]-1) % 3, a[1]); th = sum(a[j]*3**j for j in range(k))
        E = {p: [int(th[p])] for p in range(u)}
        E[v] += E.pop(q)+E.pop(q+2); E[q] = []
        for e in range(1, (own-1)//2+1):
            for x in (v-9*e, v+9*e): E[v] += E.pop(x); use.append(x)
    E.setdefault(q, []); E[q] += [u+i for i in range(b+1)]
    if case == 'X': use += [int(Pinv(k)[i]) for i in range(b)]+[int(Pinv(k)[q+b])]
    S = [([(x, y) for x in E for y in E[x]], b+u+1)]
    for h in range(q+1, (3*u-1)//2+1):
        o = b if h == q+1 else 0
        S.append(([(o+i, h+1+i) for i in range(h)]+[(o+h+i, i) for i in range(h)], 2*h+1))
        if h < (3*u-1)//2:
            S.append(([(h+i, i) for i in range(h+1)]+[(i, h+1+i) for i in range(h+1)], 2*h+2))
    W = 3*u; Q = (W-1)//2; Pw = P(k+1)
    if case == 'O': S.append((plain(W), W))
    else:
        S.append((plain(W)+[(Q, W)], W+1))
        S.append(([(p, int(Pw[p-1])) for p in range(1, W+1)], W))
    return S, use
def branch(w, d, a, centre=False):
    """5.1 with a own leaves (even); 5.1' if centre"""
    k = lg(w); q = (w-1)//2; b = 0 if centre else d-2-a; Pw = P(k); E = {p: [int(Pw[p])] for p in range(w)}; use = [q]
    for e in range(1, a//2+1):
        for x in (q-e, q+e): E[q] += E.pop(x); use.append(x)
    E[q] += [w+i for i in range(b)]; use += [int(Pinv(k)[i]) for i in range(b)]
    S = [([(x, y) for x in E for y in E[x]], w+b)]
    if b: S.append(([(p, int(Pw[p-b])) for p in range(b, w+b)], w))
    return S, use
def pair(w, d1, d2):
    q = (w-1)//2; Pw = P(lg(w)); E = {p: [int(Pw[p])] for p in range(w)}; r = (q-4, q-1)
    assert Pw[q-3] == w-4 and Pw[q-2] == w-6
    E[r[0]] += E.pop(q-3); E[r[1]] += E.pop(q-2); use = [q-4, q-3, q-2, q-1]
    for v, d in zip(r, (d1, d2)):
        for e in range(1, (d-3)//2+1):
            for x in (v-9*e, v+9*e): E[v] += E.pop(x); use.append(x)
    return [([(x, y) for x in E for y in E[x]], w)], use
def two(w):
    q = (w-1)//2; Pw = P(lg(w))
    return [([(q, 0)]+[(q+1+i, i) for i in range(q+1)]+[(i, q+2+i) for i in range(q)]+[(w, q+1)], w+1),
            ([(p, int(Pw[p-1])) for p in range(1, w+1)], w)], [q, q+1]
def copies(S, use, g):
    """Lemma 14"""
    Pg = [int(x) for x in P(lg(g))]
    return [([(x*g+a, y*g+Pg[a]) for x, y in E for a in range(g)], n*g) for E, n in S], [x*g+a for x in use for a in range(g)]

class Part:
    """One beginning.  side: 0 low, 1 high.  sid[p] = strand arriving at position p of the present row (-1: none).
    A strand s has total length base[s]+row counted from its special node or from where its arc turned."""
    def __init__(s, side):
        s.free = [0, 0]; s.side = side; s.A = 0; s.free[side] = 1; s.n = 1; s.F = 0; s.row = 0
        s.sid = np.array([-1]); s.two = {}; s.base = []; s.mate = []; s.node = []; s.special = []; s.lo = []; s.hi = []; s.maxE = 0
        s.alive = set(); s.closing = False; s.closed = []
    def new(s, L, mate=-1, node=-1):
        s.base.append(L-s.row); s.mate.append(mate); s.node.append(node); s.alive.add(len(s.base)-1); return len(s.base)-1
    def length(s, i): return s.base[i]+s.row
    def record(s, x, y, n2):
        o = 1-s.side; a = s.A+x; b = s.free[o]+y
        s.lo.append((a if s.side == 0 else b).astype(np.int32)); s.hi.append((b if s.side == 0 else a).astype(np.int32))
        s.F += len(x); s.A = s.free[o]; s.free[o] += n2; s.side = o; s.n = n2; s.row += 1; s.maxE = max(s.maxE, len(x))
    def plain(s, th):
        assert not s.two and (s.sid >= 0).all() and s.F == s.A+s.free[1-s.side]+(s.n-1)//2
        t = np.empty(s.n, int); t[th] = s.sid; s.sid = t; s.record(np.arange(s.n), th, s.n)
    def balanced(s): return s.F == s.A+s.free[1-s.side]+(s.n-1)//2
    def stage(s, E, n2):
        """any stage, given as edges; returns the arcs that begin: {position: (strand, strand)}"""
        sums = sorted(x+y for x, y in E); D = s.F-s.A-s.free[1-s.side]
        assert sums == list(range(D, D+len(E))), 'a gap in the places'
        more = max(x for x, y in E)+1-s.n                          # new numbers at the end of this row (row 5.3)
        if more > 0: s.sid = np.append(s.sid, [-1]*more); s.n += more; s.free[s.side] += more
        down = [[] for _ in range(s.n)]; born = {}
        for x, y in E: down[x].append(y)
        t = np.full(n2, -1); two = {}
        def put(y, i):
            if t[y] < 0: t[y] = i
            else: assert y not in two; two[y] = i
        for x in range(s.n):
            i = int(s.sid[x]); dn = down[x]
            if x in s.two:                                         # two strands joined
                j = s.two[x]; assert not dn; a, b = s.mate[i], s.mate[j]
                assert a >= 0 and b >= 0 and a != j, 'a special piece joined, or a cycle'
                L = s.length(i)+s.length(j); s.base[a] += L; s.mate[a] = b; s.mate[b] = a
                s.alive -= {i, j}
            elif i < 0 and len(dn) == 2:                           # an arc begins
                a = s.new(0); b = s.new(0, a); s.mate[a] = b; born[x] = (a, b); put(dn[0], a); put(dn[1], b)
            elif i >= 0 and len(dn) == 1: put(dn[0], i)
            else:                                                  # leaf or branch node
                v = len(s.special); s.special.append((s.side, len(dn)+(i >= 0), s.A+x))
                assert len(dn)+(i >= 0) not in (0, 2)
                if i >= 0 and s.mate[i] < 0 and s.closing:         # the lead of section 9: a stretch ends here
                    s.closed.append((s.node[i], v, s.length(i))); s.alive.discard(i)
                elif i >= 0:
                    a = s.mate[i]; assert a >= 0, 'two special nodes in one piece'
                    s.base[a] += s.length(i); s.mate[a] = -1; s.node[a] = v; s.alive.discard(i)
                for y in dn: put(y, s.new(0, -1, v))
        s.sid, s.two = t, two
        s.record(np.array([x for x, y in E]), np.array([y for x, y in E]), n2)
        return born
    def fan(s, w):
        q = (w-1)//2
        for h in range(1, q+1):
            s.stage([(h-1+i, i) for i in range(h)]+[(i, h+i) for i in range(h)], 2*h)
            E = [(i, h+1+i) for i in range(h)]+[(h+i, i) for i in range(h)]
            if h == q:
                Pw = P(lg(w)); E = [(int(Pw[x]), x) for x in range(w) if x != q]
            s.stage(E, 2*h+1)
        assert s.balanced()
    def path(s, t):
        """rows of width 1: a path of t edges from a leaf at number 0 (first thing built)"""
        assert s.row == 0 and t >= 1
        s.stage([(0, 0)], 1); n = np.arange(1, t+1); a, b = n//2, (n+1)//2       # edge i joins nodes i, i+1; node j has number j//2
        o = (n % 2 == 1)                                                          # node i on the other side than node 0
        x, y = np.where(o, b, a)[:t-1], np.where(o, a, b)[:t-1]                   # numbers on the first side, on the other
        f = 1-s.side
        s.lo.append((x if f == 0 else y).astype(np.int32)); s.hi.append((y if f == 0 else x).astype(np.int32))
        s.side = (f+t) % 2; s.A = t//2; s.free[s.side] = t//2+1; s.free[1-s.side] = (t-1)//2+1; s.F = t; s.row = t
    def longstart(s, t, u, turn):
        """the path, then its end v (degree 3) as the top node of the fan of width u; if turn, one more leaf on the other side"""
        s.path(t); s.closing = True; s.stage([(0, 0), (0, 1)], 2); s.closing = False; q = (u-1)//2
        for h in range(1, q+1):
            E = [(i, h+1+i) for i in range(h)]+[(h+i, i) for i in range(h)]
            if h == q: Pw = P(lg(u)); E = [(int(Pw[x]), x) for x in range(u) if x != q]
            s.stage(E, 2*h+1)
            if h < q: s.stage([(h+i, i) for i in range(h+1)]+[(i, h+1+i) for i in range(h+1)], 2*h+2)
        assert s.balanced()
        if turn: s.stage(plain(u)+[(q, u)], u+1); s.stage([(p, int(P(lg(u))[p-1])) for p in range(1, u+1)], u)
    def identity(s):
        """section 9: T = sum of (2-degree)(number) over the special nodes; 2T = d^2+wd+3q^2+3q, d = A-A'"""
        q = (s.n-1)//2; d = s.A-s.free[1-s.side]; T = sum((2-g)*x for _, g, x in s.special)
        assert (s.sid >= 0).all() and 2*T == d*d+s.n*d+3*q*q+3*q and T >= q*(q+1); return T
    def run(s, S):
        for E, n in S: s.stage(E, n)
        assert s.balanced() and s.n == S[-1][1]
    def sort(s, want, n):
        """want: {strand: position}; the other strands anywhere; n plain stages"""
        k = lg(s.n); perm = np.full(s.n, -1); at = {int(i): p for p, i in enumerate(s.sid)}; free = set(range(s.n))
        for i, p in want.items(): perm[at[i]] = p; free.remove(p)
        rest = np.where(perm < 0)[0]
        for p in rest:
            t = p if p in free else None
            if t is not None: perm[p] = t; free.remove(t)
        for p in np.where(perm < 0)[0]: perm[p] = free.pop()
        if parity(perm):
            assert len(rest) >= 2, 'odd'; perm[[rest[0], rest[1]]] = perm[[rest[1], rest[0]]]
        for th in stages(perm, k, n): s.plain(th)
        for i, p in want.items(): assert s.sid[p] == i
    def arcs(s, longest=None):
        """one strand of each arc, shortest arcs first"""
        a = [i for i in s.alive if s.mate[i] > i]; a.sort(key=lambda i: s.length(i)+s.length(s.mate[i])); return a
    def special_row(s, S, use, side, rng, shortest=False):
        """a sorting of K or K+1 stages (whichever puts the row on `side`), then the rows"""
        a = s.arcs(); K = Kof(lg(s.n)); assert len(a) >= len(use), 'too few arcs'
        a = a[:len(use)] if shortest else [a[i] for i in rng.permutation(len(a))[:len(use)]]
        s.sort({(i if rng.integers(2) else s.mate[i]): p for i, p in zip(a, use)}, K if side is None or (K % 2 == 0) == (s.side == side) else K+1)
        assert side is None or s.side == side; s.run(S)

if __name__ == '__main__':
    rng = np.random.default_rng(1); c = 0
    for u in (9, 27, 81):
        for d in range(3, u//9+4):
            for case in 'OX':
                for g in ((1, 3, 9) if u < 81 else (1, 3)):
                    s = Part(int(rng.integers(2))); s.fan(u*g); s.run([(plain(u*g), u*g)])
                    S, use = copies(*grow(u, d, case), g); assert len(set(use)) == len(use)
                    side = s.side; old = len(s.special); r0 = None
                    try: s.special_row(S, use, None, rng)
                    except AssertionError as e:
                        if str(e) == 'too few arcs': continue
                        raise
                    sp = s.special[old:]; vs = [x for x in sp if x[1] == d]; lf = [x for x in sp if x[1] == 1]
                    assert len(vs) == g and len(lf) == g*(d-2) and len(sp) == g*(d-1) and s.n == 3*u*g
                    vside = vs[0][0]; assert all(x[0] == (vside if case == 'O' else 1-vside) for x in lf); c += 1
    print('growing steps with copies right:', c)
