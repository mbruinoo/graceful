"""Test identity (both forms), the derived 4Dn, and the hole-bound chain on stored cores."""
import sys; sys.path.insert(0, '.')
from qcore import *
from collections import Counter
cnt = Counter(); bad = []
for name, J, A, q, core in load(STORED):
    e = check(J, A, q, core)
    if e: bad.append((name, J, "hyp", e)); continue
    Q = quantities(J, A, q, core)
    f1 = report_formula_4Dn(J, A, Q['n'], Q['X'], Q['H'])
    f2 = derived_4Dn(J, A, q, Q['n'], Q['X'], Q['H'])
    if not (4 * Q['Dn'] == f1 == f2): bad.append((name, J, "formula", 4 * Q['Dn'], f1, f2))
    cnt[(name, 'all-same' if Q['n'] == 0 else 'mixed')] += 1
    # hole-bound chain where it applies
    a = A // 2
    if A % 2 == 0 and Q['s'] >= J - 1:   # (b)/(c) even
        W = (a + 1) * J - 1; lo = 1
    elif A % 2 == 1 and Q['n'] == 0:
        W = (a + 2) * J - 2; lo = 0
    else:
        continue
    hubs = [p[-1] for p, L, d in core]
    side_cells = set()
    for p, L, d in core:
        for k in range(1, A + 1):
            if (k % 2 == 1) == hub_top(A): side_cells.add(p[k - 1])
    holes = [(p[-1], x) for p, L, d in core for sm, x in L if sm and x <= W]
    assert max(hubs) <= W and min(hubs) >= (W - 2 * J + 2), (name, J)
    assert all(x <= W for x in side_cells) and len(side_cells) == a * J + (A % 2) * J
    assert len(holes) == J - 1, (name, J, len(holes))
    assert Q['Dn'] >= sum(h - x for h, x in holes)
    cnt[('holechain-ok', A)] += 1
print(dict(cnt)); print("bad:", bad)
