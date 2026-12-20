#!/usr/bin/env python3
"""Vertex enumeration (cddlib in floating point; each vertex rationalised and re-checked exactly) of P_M = (degree polytope) cap (b nonincreasing).
Claim tested: the vertices of P_M are exactly the 2^(M-1) nonincreasing threshold sequences.

python3 vert.py M
"""
import sys, itertools
import cdd
from fractions import Fraction

M = int(sys.argv[1])
rows = []   # cdd H-format: [b, -a...] meaning b - a.x >= 0
for a in range(M + 1):
    for c in range(M - a + 1):
        if a == 0 and c == 0: continue
        r = [0] * M
        for i in range(a): r[i] += 1
        for i in range(M - c, M): r[i] -= 1
        rows.append([a * (M - c - 1)] + [-x for x in r])
for i in range(M - 1):
    r = [0] * M; r[i] = -1; r[i + 1] = 1
    rows.append([0] + [-x for x in r])
mat = cdd.matrix_from_array(rows, rep_type=cdd.RepType.INEQUALITY)  # float cddlib; vertices re-checked exactly below
poly = cdd.polyhedron_from_matrix(mat)
gen = cdd.copy_generators(poly)
V = [tuple(Fraction(x).limit_denominator(1000) for x in g[1:]) for g in gen.array if g[0] == 1]
for v in V:  # exact feasibility check of each rationalised vertex
    assert all(r[0] + sum(Fraction(a) * x for a, x in zip(r[1:], v)) >= 0 for r in rows), v
rays = [g for g in gen.array if g[0] == 0]


def thresholds(M):
    out = set()
    for bits in itertools.product([0, 1], repeat=M - 1):
        deg = [0]
        for v, bt in enumerate(bits, 1):
            deg = [x + 1 for x in deg] + [v] if bt else deg + [0]
        out.add(tuple(sorted(deg, reverse=True)))
    return out


T = thresholds(M)
Vs = set(tuple(int(x) if x.denominator == 1 else x for x in v) for v in V)
print(f'M={M}: {len(V)} vertices, {len(rays)} rays; thresholds {len(T)}; '
      f'vertices == thresholds: {Vs == T}; non-integer vertices: {sum(1 for v in V if any(x.denominator != 1 for x in v))}')
