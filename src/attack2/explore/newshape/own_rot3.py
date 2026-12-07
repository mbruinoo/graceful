#!/usr/bin/env python3
"""Coordinator's check of family Rot3 (mix23/REPORT.md §2), written from the formulas, not from family.py.
n legs of length 2 and n of length 3 at offset m, for 7n >= 6m+3, n <= m. Checked from the definition, and as a graceful
spider on top of the base leg 0, m, 1, m-1, ..."""
import sys
sys.dont_write_bytecode = True
def perm(n):                      # Lemma S
    if n % 2:
        h = n // 2
        return {i: (i + h + 1 if i <= h else i - h) for i in range(1, n + 1)}
    # n even: any permutation with distinct sums in the window, found by CP-SAT (not the report's five-piece formula)
    from ortools.sat.python import cp_model
    h = n // 2; lo, hi = h + 1, 3 * h + 1
    mdl = cp_model.CpModel(); v = [mdl.NewIntVar(1, n, '') for _ in range(n)]
    mdl.AddAllDifferent(v); sm = [v[i] + i + 1 for i in range(n)]
    mdl.AddAllDifferent(sm)
    for e in sm: mdl.Add(e >= lo); mdl.Add(e <= hi)
    sv = cp_model.CpSolver(); sv.parameters.num_workers = 4
    assert sv.Solve(mdl) in (cp_model.OPTIMAL, cp_model.FEASIBLE)
    return {i + 1: sv.Value(v[i]) for i in range(n)}
_cache = {}
def perm(n, _p=perm):
    if n not in _cache: _cache[n] = _p(n)
    return _cache[n]
def rot3(m, n):
    p = 4 * n - 2 * m - 1; q = 2 * n - p; mu = 4 * n - 3 * m - 1
    d = lambda x, r: (2 * x - 1) % r + 1
    pi = perm(n); legs = []; V = {}
    for i in range(1, n + 1): V[i + pi[i] + mu - n - 1] = 2 * n + i
    for x in range(1, p + 1):
        A = 5 * n - p + d(x, p)
        legs.append((A, x, V[x]) if x in V else (A, x))
    for y in range(1, q + 1): legs.append((3 * n + d(y, q), p + y))
    return [tuple(m + r for r in l) for l in legs]
def check(m, legs):
    N = sum(map(len, legs)); want = list(range(m + 1, m + N + 1))
    lab = sorted(x for l in legs for x in l); ln = []
    for l in legs:
        prev = 0; last = 10**9
        for x in l:
            e = abs(x - prev); assert e < last; last = e; ln.append(e); prev = x
    assert lab == want and sorted(ln) == want
    path = [0]; lo, hi = 1, m
    for j in range(m): path.append(hi if j % 2 == 0 else lo); hi -= j % 2 == 0; lo += j % 2
    edges = ln + [abs(a - b) for a, b in zip(path, path[1:])]
    assert sorted(path + lab) == list(range(m + N + 1)) and sorted(edges) == list(range(1, m + N + 1))
M = int(sys.argv[1]); cnt = 0; below = 0
for m in range(1, M + 1):
    for n in range(-(-(6 * m + 3) // 7), m + 1):
        L = rot3(m, n); assert sum(len(l) == 2 for l in L) == n == sum(len(l) == 3 for l in L)
        check(m, L); cnt += 1
    if m >= 3: assert 2 * (-(-(6 * m + 3) // 7)) <= 2 * m
print(f"Rot3: {cnt} blocks, m <= {M}, all valid top blocks and graceful spiders on the base leg; k = 2*ceil((6m+3)/7) <= 2m for every 3 <= m <= {M}")
