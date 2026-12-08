"""Referee BV: exhaustive check of the two-pointer lemma (band2 REPORT §2) from the definitions.

Every graceful placement with m edges (one bracket per length 1..m on labels 0..m, forming a tree),
m <= MMAX.  For each gap g (0..m+1) usable per Lemma IC (crossing set = {r..m}), and for each existing
receiver (L = g-r, R = g+r-1), insert the leaf, then compute the crossing sets of gaps g and g+1 in the
new placement directly and compare with the lemma's claims, both in the report's "old label" wording
and in label coordinates (new labels L-1 / L+1, R-1 / R+1 shifted).
"""
import sys
from itertools import product

MMAX = int(sys.argv[1]) if len(sys.argv) > 1 else 8


def is_tree(n, edges):
    par = list(range(n))
    def f(x):
        while par[x] != x:
            par[x] = par[par[x]]
            x = par[x]
        return x
    for a, b in edges:
        ra, rb = f(a), f(b)
        if ra == rb:
            return False
        par[ra] = rb
    return True


def placements(m):
    # length d bracket at [a, a+d], a in 0..m-d
    for starts in product(*[range(m - d + 1) for d in range(1, m + 1)]):
        edges = [(a, a + d) for d, a in zip(range(1, m + 1), starts)]
        if is_tree(m + 1, edges):
            yield edges


def crossing(edges, g):
    return sorted(b - a for a, b in edges if a <= g - 1 and b >= g)


def usable(edges, m, g):
    c = crossing(edges, g)
    if not c:
        return m + 1
    r = c[0]
    return r if c == list(range(r, m + 1)) else None


def insert(edges, g, recv):
    # new point at label g; old labels >= g shift by 1; leaf joined to old label recv
    sh = lambda x: x + 1 if x >= g else x
    e2 = [(sh(a), sh(b)) for a, b in edges]
    rv = sh(recv)
    e2.append((min(rv, g), max(rv, g)))
    return e2


stats = dict(cases=0, fail_label=0, fail_oldwording=0, r1_cases=0)
bad = []
for m in range(1, MMAX + 1):
    for edges in placements(m):
        for g in range(0, m + 2):
            r = usable(edges, m, g)
            if r is None:
                continue
            L, R = g - r, g + r - 1
            for side, recv in (("L", L), ("R", R)):
                if not (0 <= recv <= m):
                    continue
                e2 = insert(edges, g, recv)
                m2 = m + 1
                assert sorted(b - a for a, b in e2) == list(range(1, m2 + 1))
                for gg in (g, g + 1):
                    r2 = usable(e2, m2, gg)
                    stats["cases"] += 1
                    if r == 1:
                        stats["r1_cases"] += 1
                    # lemma's claimed r and moved receiver, in new label coordinates
                    if side == "L":
                        exp_r = r if gg == g else r + 1
                        # fixed receiver: L (label unchanged, L < g)
                        # moving receiver R': new-label coordinate R-1+1=R (gap g) or R+2 (gap g+1)
                        # i.e. "t" moves -1 / +1 relative to the top block shift
                        newR = gg + r2 - 1 if r2 is not None else None
                        exp_newR = R if gg == g else R + 2
                        ok = (r2 == exp_r and gg - r2 == L and newR == exp_newR)
                        # old-label wording: receiver = vertex at old label R-1 / R+1
                        old = R - 1 if gg == g else R + 1
                        old_new = old + 1 if old >= g else old
                        ok_old = ok and (old_new == newR)
                    else:
                        exp_r = r + 1 if gg == g else r
                        newL = gg - r2 if r2 is not None else None
                        exp_newL = L - 1 if gg == g else L + 1   # label coordinate (labels < g unchanged)
                        ok = (r2 == exp_r and gg + r2 - 1 == R + 1 and newL == exp_newL)
                        old = L - 1 if gg == g else L + 1
                        old_new = old + 1 if old >= g else old
                        ok_old = ok and (old_new == newL)
                    if not ok:
                        stats["fail_label"] += 1
                        bad.append((m, edges, g, side, gg))
                    if not ok_old:
                        stats["fail_oldwording"] += 1
                        if r != 1:
                            bad.append(("oldwording r>=2", m, edges, g, side, gg))
                        elif len([b for b in bad if b[0] == "r1ex"]) < 2:
                            bad.append(("r1ex", m, edges, g, side, gg))
print(stats)
for b in bad[:10]:
    print(b)
