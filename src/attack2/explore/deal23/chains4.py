# Nested chains of distinct-hub rows in the Family 4 shift set F (J = 2k, k odd):
# which sets of sizes N (the partial multiplicity sums) can be realised by one nested chain.
import itertools, sys
from jump import is_jump
J = int(sys.argv[1]); k = J // 2
F = [t for t in range(-(k+1), k+1) if t not in (-k, -1)]
rows = [frozenset(U) for n in range(1, J+1) for U in itertools.combinations(F, n) if sum(U) == 0 and is_jump(U)]
rows.sort(key=len)
# maximal chains ending in F: DP over subset order
best = {}
def chains(U):
    if U in best: return best[U]
    res = {frozenset([len(U)])}
    for W in rows:
        if len(W) < len(U) and W < U:
            for c in chains(W): res.add(c | {len(U)})
    best[U] = res; return res
full = frozenset(F)
cs = chains(full)
mx = [c for c in cs if not any(c < d for d in cs)]
for c in sorted(mx, key=lambda c: sorted(c)): print(sorted(c))
