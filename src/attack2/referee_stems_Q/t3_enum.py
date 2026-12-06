"""Enumerate small cores with Q's own model; test identity, derived formula,
hole chain (b)/(c), congruences, on every solution (own checker re-verifies)."""
import sys, time; sys.path.insert(0, '.')
from qcore import *
from qsat import build, solve, Coll
from collections import Counter
cap = int(sys.argv[1]) if len(sys.argv) > 1 else 300
stats = Counter(); fails = []
def test(J, A, q, core):
    e = check(J, A, q, core)
    if e: fails.append(("hyp", J, A, q, e, core)); return
    Q = quantities(J, A, q, core); n = Q['n']; s = Q['s']; a = A // 2
    if 4 * Q['Dn'] != report_formula_4Dn(J, A, n, Q['X'], Q['H']): fails.append(("formula", J, A, q, core))
    if n == 0 and 8 * Q['Dn'] != A * J * (J - 1): fails.append(("same-identity", J, A, q, core))
    if A % 2 == 0 and s >= J - 1:
        if ((6 - a) * J - 4) * (J - 1) + n * ((a + 1) * J - 1) < 0: fails.append(("(c)", J, A, q, core))
    if n == 0 and ((12 - A) * J - 8) * (J - 1) < 0: fails.append(("(b)", J, A, q, core))
    stats[(A, J, q, n)] += 1
t0 = time.time()
for A in range(1, 7):
    for J in range(1, 5):
        for q in range(1, 3):
            for n in range(0, J * q + 1):
                r = build(J, A, q, n)
                if r is None: continue
                m, ex = r
                cb = Coll(ex, cap, lambda core, J=J, A=A, q=q: test(J, A, q, core))
                solve(m, 20, enum=True, cb=cb)
print("solutions tested per (A,J,q,n):", dict(stats))
print("total", sum(stats.values()), "fails", len(fails), fails[:3], "time %.0fs" % (time.time() - t0))
