#!/usr/bin/env python3
"""Notes/zero_few_leaves.md, sections 5 and 6 (all principal nodes in the outer opening), carried out on real numbers.
k = 5 (no edge inside a list) or k = 8 (two such edges, lengths 1 and 2). The outer opening: every principal node, v on 0,
one edge e-i whose far end i lies outside it. Passes: admissible matchings (Theorem L, section 4). The inner opening: no
principal node, grown by rounds of squares (one more path each time). Meeting: the join of Theorem L, and the edge e-i.
Tested at the end, from the numbers alone: 0..N once, 1..N once, a tree, the degrees of the tree aimed at, v on 0."""
import random, sys
from ortools.sat.python import cp_model as cp
rnd = random.Random(5)
def sol(m, t=20):
    s = cp.CpSolver(); s.parameters.num_workers = 1; s.parameters.max_time_in_seconds = t; s.parameters.random_seed = rnd.randrange(10**6)
    return s if s.Solve(m) in (cp.OPTIMAL, cp.FEASIBLE) else None
def adj(E):
    A = {}
    for a, b in E: A.setdefault(a, []).append(b); A.setdefault(b, []).append(a)
    return A
def comps(nodes, E):
    A = adj(E); seen = set(); out = []
    for n in nodes:
        if n in seen: continue
        st = [n]; seen.add(n); c = set()
        while st:
            q = st.pop(); c.add(q)
            for r in A.get(q, []):
                if r not in seen: seen.add(r); st.append(r)
        out.append(c)
    return out
def forest(U, V, M, deg, exc, paid, good):
    """edges between X and Y with the sums 0..M-1 except those paid; degrees given; no cycle; good(component) holds"""
    m = cp.CpModel(); d = dict(deg)
    for e in exc:
        for q in e: d[q] -= 1
    z = {(i, j): m.NewBoolVar('') for i in range(U) for j in range(V) if i+j < M and i+j not in paid}
    for i in range(U): m.Add(sum(z[i, j] for j in range(V) if (i, j) in z) == d['x', i])
    for j in range(V): m.Add(sum(z[i, j] for i in range(U) if (i, j) in z) == d['y', j])
    for s in range(M):
        if s not in paid: m.Add(sum(z[i, s-i] for i in range(U) if (i, s-i) in z) == 1)
    for _ in range(150):
        s = sol(m)
        if not s: return None
        E = [(('x', i), ('y', j)) for (i, j), b in z.items() if s.Value(b)] + list(exc); bad = 0
        for c in comps(list(deg), E):
            ed = [e for e in E if e[0] in c]
            if len(ed) >= len(c) or not good(c, ed):
                bad = 1; m.AddBoolOr([z[e[0][1], e[1][1]].Not() for e in ed if e not in exc])
        if not bad: return E
    return None
def admissible(k):
    p = 2*k-1; out = [-1]*p
    def rec(i, ys, ss):
        if i == p: return True
        c = [y for y in range(p) if y not in ys and k-1 <= i+y <= 3*k-3 and i+y not in ss]; rnd.shuffle(c)
        for y in c:
            out[i] = y
            if rec(i+1, ys | {y}, ss | {i+y}): return True
        return False
    if p > 9:                                           # larger p: by the solver
        m = cp.CpModel(); q = [m.NewIntVar(0, p-1, '') for _ in range(p)]; S = [m.NewIntVar(k-1, 3*k-3, '') for _ in q]
        m.AddAllDifferent(q); m.AddAllDifferent(S)
        for i in range(p): m.Add(S[i] == q[i]+i)
        for i in rnd.sample(range(p), 3): m.AddHint(q[i], rnd.randrange(p))
        m.Maximize(sum(rnd.randint(-9, 9)*a for a in q)); s = sol(m, .3)
        return [s.Value(a) for a in q]
    rec(0, frozenset(), frozenset()); return out
def squares_rounds(U, V, E, r, k):
    """state r: marks last 2r places of X, sums 0..U+V-r-1 used; to state k"""
    E = list(E)
    while r < k:
        assert U + V - r == (U-2*r) + V + r
        for i in range(2*r+1):
            y = V + (i + r) % (2*r+1); E += [(('x', U-2*r+i), ('y', y)), (('x', U+1+i), ('y', y))]
        U += 2*r+2; V += 2*r+1; r += 1
    return U, V, E
def inner(k):
    if k < 8: return squares_rounds(1+1, 1, [(('x', 0), ('y', 0)), (('x', 1), ('y', 0))], 1, k)
    while 1:                                            # k = 8: state 6 with exceptions of lengths 1 and 2
        r = 6; i, j = rnd.randint(2, 6), rnd.randint(2, 6); V = r*r - (2*i+1) - (2*j+1); U = V + r
        exc = [(('x', i), ('x', i+1)), (('y', j), ('y', j+2))]
        if not 8 <= V <= 22 or j+2 >= V or i+1 >= U-2*r: continue
        deg = {('x', a): 1 if a >= U-2*r else 2 for a in range(U)}; deg.update({('y', b): 2 for b in range(V)})
        E = forest(U, V, U+V-r, deg, exc, {0, 1}, lambda c, ed: sum(e in exc for e in ed) <= 1)
        if E: return squares_rounds(U, V, E, r, k)
def outer(k, passes, dv, dc, tries=40):
    """v of degree dv on X-place 0, c of degree dc on a low place, e low on X; the solver chooses the dv+dc-2 leaves."""
    p = 2*k-1; leaves = dv + dc - 2
    while 1:
        V = rnd.randint(5, 9) if k == 2 else rnd.randint(16, 30) if k == 5 else rnd.randint(30, 46)
        ystar = V + p*(passes+1); D = rnd.randint(2-dc, 2)         # D: sum of 2-degree over X
        U = V + k-1 + D; M = U+V-k
        c = (rnd.choice('xy'), rnd.randint(1, 8)); e = ('x', rnd.randint(1, 12)); s0 = e[1] + ystar
        if s0 >= M or c == e or U < (p+14 if k > 2 else p+3): continue
        m = cp.CpModel(); z = {(i, j): m.NewBoolVar('') for i in range(U) for j in range(V) if i+j < M and i+j != s0}
        leaf = {q: m.NewBoolVar('') for q in [('x', i) for i in range(1, U-p)] + [('y', j) for j in range(V)] if q not in (c, e)}
        m.Add(sum(leaf.values()) == leaves)
        def deg(q):
            if q == ('x', 0): return dv
            if q == c: return dc
            if q == e or (q[0] == 'x' and q[1] >= U-p): return 1
            return 2 - leaf[q]
        for i in range(U): m.Add(sum(z[i, j] for j in range(V) if (i, j) in z) == deg(('x', i)))
        for j in range(V): m.Add(sum(z[i, j] for i in range(U) if (i, j) in z) == deg(('y', j)))
        for s in range(M):
            if s != s0: m.Add(sum(z[i, s-i] for i in range(U) if (i, s-i) in z) == 1)
        for _ in range(tries):
            s = sol(m, 10)
            if not s: break
            E = [(('x', i), ('y', j)) for (i, j), b in z.items() if s.Value(b)]; bad = 0
            for C in comps([('x', i) for i in range(U)] + [('y', j) for j in range(V)], E):
                ed = [q for q in E if q[0] in C]
                if len(ed) >= len(C) or not (e in C or any(q[0] == 'x' and q[1] >= U-p for q in C)):
                    bad = 1; m.AddBoolOr([z[q[0][1], q[1][1]].Not() for q in ed])
            if not bad: return U, V, E, e, ystar, sorted([dv, dc] + [1]*leaves)
def run(k, passes, kind, dc):
    p = 2*k-1; U, V, E, e, ystar, want = outer(k, passes, kind, dc); U2, V2, E2 = inner(k)
    for q in range(passes): al, be = admissible(k), admissible(k); E, U, V = grow(E, U, V, p, al, be)
    assert ystar == V + p
    N = U+V+U2+V2-1; num = {}                            # left i = i, right j = N-j; outer X left; inner marked list is Y
    f = lambda q: q[1] if q[0] == 'x' else N-q[1]
    YT = V + U2; XT = U + V2                            # list sizes in all
    g = lambda q: ('y', YT-1-q[1]) if q[0] == 'x' else ('x', XT-1-q[1])
    for tries in range(400):
        # a last pass is redone until the union is one tree (Theorem L does this with a prescribed permutation)
        al, be = admissible(k), admissible(k); E1, _, _ = grow(E[:-4*k+2], U-p, V-p, p, al, be)
        F = E1 + [(g(a), g(b)) for a, b in E2] + [(('x', U-p+i), ('y', V+(i+k-1) % p)) for i in range(p)] + [(e, ('y', ystar))]
        if len(comps({q for d in F for q in d}, F)) == 1: break
    else: return None
    F = [(f(a), f(b)) for a, b in F]; A = adj(F)
    assert sorted(A) == list(range(N+1)) and sorted(abs(a-b) for a, b in F) == list(range(1, N+1)) and len(F) == N
    assert sorted(len(x) for x in A.values() if len(x) != 2) == [x for x in want if x != 2] and len(A[0]) == kind
    inside = sum((a < XT) == (b < XT) for a, b in F)
    return N, want, inside, F
def grow(E, U, V, p, al, be):
    E = list(E)
    for i in range(p): E.append((('x', U-p+i), ('y', V+al[i])))
    for y in range(p): E.append((('x', U+be[y]), ('y', V+y)))
    return E, U+p, V+p
if __name__ == '__main__':
    for k, passes, kind, dc, times in ((5, 1, 2, 5, 5), (5, 2, 3, 4, 5), (8, 1, 2, 5, 2), (8, 2, 3, 6, 2)):
        out = []
        while len(out) < times:
            r = run(k, passes, kind, dc)
            if r: out.append(r)
        print('k=%d, %d passes, degree of v %d: %d graceful trees with v on 0; N =' % (k, passes, kind, times), [r[0] for r in out],
              '; edges inside a list:', sorted({r[2] for r in out}), '; degrees not 2:', out[0][1], flush=True)
