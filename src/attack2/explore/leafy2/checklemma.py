# Independent check of the conveyor lemma on EVERY graceful placement (not only buildable ones), n <= N:
# after inserting at a usable gap g (length r) onto the left receiver g-r, gap g is usable with length r and
# its receivers are (same left vertex, old label g+r-2); onto the right receiver g+r-1, gap g+1 is usable with
# length r and its receivers are (old label g-r+1, same right vertex).
import sys, itertools
from lib import norm, catalogue, insert
def placements(m):           # all graceful labellings of trees with m edges (brute force over a_d)
    def rec(d, E, used):
        if d > m:
            # connectivity check (m edges on m+1 vertices: connected iff acyclic)
            par = list(range(m + 1))
            def f(x):
                while par[x] != x: par[x] = par[par[x]]; x = par[x]
                return x
            for a, b in E:
                ra, rb = f(a), f(b)
                if ra == rb: return
                par[ra] = rb
            yield tuple(E); return
        for a in range(0, m - d + 1):
            yield from rec(d + 1, E + [(a, a + d)], used)
    yield from rec(1, [], None)
N = int(sys.argv[1]); 
for n in range(2, N + 1):
    m = n - 1; cnt = checks = 0
    for E in placements(m):
        cnt += 1
        newlab = lambda x, g: x + 1 if x >= g else x
        for g, t, r in catalogue(E):
            F = insert(E, g, t)
            if t == g - r: ng, want = g, (newlab(g - r, g), newlab(g + r - 2, g))
            else: ng, want = g + 1, (newlab(g - r + 1, g), newlab(g + r - 1, g))
            got = {(tt) for gg, tt, rr in catalogue(F) if gg == ng and rr == r}
            exp = {x for x in want if 0 <= x <= m + 1}
            # receivers of gap ng are ng-r and ng+r-1 in new labels
            assert {ng - r, ng + r - 1} & set(range(m + 2)) == got, (E, g, t, r, F, got)
            assert all(x in (ng - r, ng + r - 1) for x in exp), (E, g, t)
            checks += 1
    print(f'n={n}: tree placements {cnt}, insertions checked {checks}, failures 0'); sys.stdout.flush()
