#!/usr/bin/env python3
"""tail.py I: closes the list for ALL b. (1) largest N fixed by a solution space; (2) for every space with N free, the last N at which any two of the
slots 0, N, A, x, s.., B change order: beyond it validity depends only on N mod the denominators. (3) both must lie below the range list.py scans (45 and 120)."""
import sys, math, itertools, io, contextlib
I = sys.argv[1]; sys.argv = ['list.py', I]
import list as M
from fractions import Fraction as Q
V = M.V; fx = [int(-dict(s)[0][V]) if (-dict(s)[0][V]).denominator == 1 else 0 for s in M.spaces if 0 in dict(s)]
last = 0; den = 1; cnt = 0; live = 0
for s in M.spaces:
    d = dict(s)
    if 0 in d: continue
    assert all(k in d for k in range(1, V)); cnt += 1
    F = [(Q(0), Q(0)), (Q(1), Q(0))]+[(-d[k][0], -d[k][V]) for k in range(1, V)]
    for b in [(Q(0), Q(k)) for k in range(1, int(I)+4)]+[(Q(1), Q(-k)) for k in range(1, int(I)+4)]:
        for (p, q), (r, t) in itertools.combinations(F+[b], 2):
            if p != r: last = max(last, (t-q)/(p-r))
    for p, q in F: den = math.lcm(den, p.denominator, q.denominator)
print("I=%s: largest fixed N %d; %d spaces with N free, last change of order at N=%.1f, period %d" % (I, max(fx), cnt, float(last), den))
