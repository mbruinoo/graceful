#!/usr/bin/env python3
"""The low part of notes/zero_few_leaves.md, section 3, built node by node and tested from the edges.
A(d,f): v at distance d from x; x has two arms.  B(z,f): v has a neighbour u, and a path of z edges starts at v.
Tested: every place below the top of the squares is used, every sum 0..top once, no cycle, v on place 0,
v's path is the one asked for, all free path ends on the last places of X, all with at most 4f+4 edges."""
import sys
def squares(f, x0, y0):
    """f rounds of squares on X-places x0.. and Y-places y0..; edges (x, y)"""
    E = []
    for r in range(f):
        for i in range(2*r+1):
            y = y0 + r*r + (i + r) % (2*r+1)
            base = x0 + r*r - r                       # last 2r places of X begin here (r=0: x0)
            E += [(base + i, y), (base + 2*r+1 + i, y)] if r else [(x0, y0), (x0+1, y0)]
    return E
def walk(A, s, n):
    out = [s]; p, c = s, n
    while 1:
        out.append(c); q = [w for w in A[c] if w != p]
        if len(q) != 1: return out
        p, c = c, q[0]
def test(kind, d, f):
    E = []                                            # edges as (('x',i),('y',j))
    if kind == 'A':                                   # zigzag of d edges from v to x; x is an X-place
        p = d // 2
        if d % 2 == 0:
            path = [('x', i//2) if i % 2 == 0 else ('y', i//2) for i in range(d+1)]; x0, y0 = p, p
        else:
            path = [('y', i//2) if i % 2 == 0 else ('x', i//2) for i in range(d+1)]; x0, y0 = p, p+1
    else:                                             # zigzag of d = z edges; u on Y-place z; then a jump
        path = [('x', i//2) if i % 2 == 0 else ('y', i//2) for i in range(d+1)]
        x0, y0 = d//2 + 1, (d+1)//2
    side = lambda a, b: (a, b) if a[0] == 'x' else (b, a)
    E += [side(a, b) for a, b in zip(path, path[1:])]
    first = d + (kind == 'B')
    if kind == 'B': E.append((('x', 0), ('y', d)))
    Q = [(('x', a), ('y', b)) for a, b in squares(f, x0, y0)]
    sums = sorted(a[1]+b[1] for a, b in E+Q)
    assert sums == list(range(first + 2*f*f)), (kind, d, f)
    assert min(a[1]+b[1] for a, b in Q) == first
    A = {}
    for a, b in E+Q: A.setdefault(a, []).append(b); A.setdefault(b, []).append(a)
    X = {n[1] for n in A if n[0] == 'x'}; Y = {n[1] for n in A if n[0] == 'y'} - ({d} if kind == 'B' else set())
    assert X == set(range(x0 + f*f + f)) and Y == set(range(y0 + f*f))
    assert path[0][1] == 0
    top = [('x', x0 + f*f - f + i) for i in range(2*f)]
    assert all(len(A[t]) == 1 for t in top)
    seen = set(); arms = None
    for t in top:
        if t in seen: continue
        w = walk(A, t, A[t][0])
        if kind == 'A' and w[-1] == path[-1]:        # reached x (three neighbours, or two if d = 0)
            seen.add(t); arms = (arms or []) + [len(w)-1]; continue
        seen |= {w[0], w[-1]}
        if kind == 'A' and d == 0 and ('x', 0) in w: i = w.index(('x', 0)); arms = [i, len(w)-1-i]
        assert w[-1] in top and len(w)-1 <= 4*f+4
    if kind == 'A':
        assert len(arms) == 2 and max(arms) <= 2*f+2
        if d: assert len(A[path[-1]]) == 3
    else:                                             # the path of z edges ends loose; the jump and its sum are above
        e = path[-1]; assert len(A[e]) == 1 and e[1] == d//2
        other = 'y' if e[0] == 'x' else 'x'
        J = (x0 if other == 'x' else y0) + 2*f*f + 2
        assert J + e[1] >= first + 2*f*f and len(A[('x', 0)]) == 2 and A[('y', d)] == [('x', 0)]
    assert len(E)+len(Q) < len(A)
c = 0
for f in (2, 3, 7, 20, 41):
    for d in list(range(0, 30)) + [101, 500, 6*f*f, 6*f*f+1]:
        test('A', d, f); c += 1
        if d > 2*f*f + 1: test('B', d, f); c += 1
print('low parts built and tested:', c, '- all pass')
