# Coverage metric: what share of all trees on n vertices is covered by a PROVED stacking theorem of this notebook
# (README section 15) on top of a small tree that is graceful with 0 at the gluing vertex v (checked by search)?
# Arms at v, all of one kind, plus a leaves at v; the rest T' has m >= 1 edges:
#   legs of 2 edges (Theorem F):   2a+b >= 2m+1 (b odd) or 2m+2 (b even)
#   legs of 3 edges (BP3):         b odd, a+b >= 2m+1
#   legs of 4 edges (BP4):         b odd <= 2m+1, a >= 2m+1-b
#   stars with c >= 2 leaves hung by the centre (Theorem S): k = 2j+1 <= 2m+1 or k = 2j+2 <= 2m, a >= m-j
# "known" = in one of the seven classical families of ../overlap/overlap.py.  "BC" = the covering instance has
# a = 0 and exactly 2m+1 equal arms, which is Bell-Cummins 2019 Thm 3.1 (Classical).
import sys, networkx as nx
sys.path.insert(0, '../overlap')
import overlap as ov
from cover import graceful_zero
def branches(T, v):
    R = T.copy(); R.remove_node(v); out = []
    for comp in nx.connected_components(R):
        S = T.subgraph(comp); u = [x for x in T[v] if x in comp][0]; k = len(comp); kind = None
        if k == 1: kind = ('leaf',)
        elif max(d for _, d in S.degree()) <= 2 and S.degree(u) == 1 and k in (2, 3, 4): kind = ('leg', k)
        if k >= 3 and S.degree(u) == k - 1: kind = ('star', k - 1)         # centre u with k-1 leaves (k-1 >= 2)
        out.append((kind, comp))
    return out
def covered(T):
    n = T.number_of_nodes(); best = None
    for v in T:
        br = branches(T, v); leaves = [c for k, c in br if k == ('leaf',)]
        kinds = {k for k, c in br if k and k != ('leaf',)}
        for kind in kinds:
            arms = [c for k, c in br if k == kind]; size = len(arms[0])
            for b in range(len(arms), 0, -1):
                for a in range(len(leaves), -1, -1):
                    m = n - 1 - a - b * size
                    if m < 1: continue
                    if kind == ('leg', 2): ok = 2 * a + b >= 2 * m + (1 if b % 2 else 2)
                    elif kind == ('leg', 3): ok = b % 2 == 1 and a + b >= 2 * m + 1
                    elif kind == ('leg', 4): ok = b % 2 == 1 and b <= 2 * m + 1 and a >= 2 * m + 1 - b
                    else:
                        j = (b - 1) // 2; ok = (b <= 2 * m + 1 if b % 2 else b <= 2 * m) and a >= m - j
                    if not ok: continue
                    R = T.copy()
                    for c in leaves[:a] + arms[:b]: R.remove_nodes_from(c)
                    if graceful_zero(R, v):
                        bc = a == 0 and b == 2 * m + 1
                        if not bc: return 'ours'
                        best = 'BC'
    return best
for n in range(8, int(sys.argv[1]) + 1):
    tot = known = cov = new = newbc = 0
    for T in nx.nonisomorphic_trees(n):
        tot += 1; L = ov.legs(T)
        k = ov.caterpillar(T) or nx.diameter(T) <= 5 or ov.symmetrical(T) or (L is not None and (len(L) <= 4 or L == list(range(1, len(L) + 1)))) or ov.firecracker(T) or ov.banana(T)
        known += k
        if k and len(sys.argv) > 2: continue
        c = covered(T); cov += c is not None
        if not k: new += c == 'ours'; newbc += c == 'BC'
    print(f"n={n}: trees {tot}; in a classical family {known} ({100*known/tot:.1f}%); covered by a stacking theorem here {cov if len(sys.argv) <= 2 else '-'}; outside every classical family and covered: {new} ({100*new/tot:.2f}% of all trees, {100*new/max(1,tot-known):.2f}% of the uncovered), plus {newbc} only via the Bell-Cummins case", flush=True)
