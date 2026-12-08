# zero.py DATA [cls] : label-0 statement refined: does every vertex of degree >= 3 or with a leaf neighbour sit at 0
# in some placement of the class?  Lists, per n, the vertices that never sit at 0 by (degree, #leaf neighbours) and
# the counterexamples to the refined statement.
import sys; sys.path.insert(0, '.'); import atlasq
A = atlasq.Atlas(sys.argv[1]); cls = sys.argv[2] if len(sys.argv) > 2 else 'LD'
fmt = lambda T: ' '.join('%d-%d' % e for e in T.edges)
for m in range(1, A.max_m() + 1):
    trees_bad = 0; refined_bad = []; nv = 0
    for T in A.trees(m):
        if cls not in T.sets: continue
        deg = [0] * T.n; nb = [[] for _ in range(T.n)]
        for a, b in T.edges: deg[a] += 1; deg[b] += 1; nb[a].append(b); nb[b].append(a)
        miss = set(range(T.n)) - T.sets[cls]['zero']
        if miss: trees_bad += 1; nv += len(miss)
        for v in miss:
            if deg[v] >= 3 or any(deg[w] == 1 for w in nb[v]): refined_bad.append((T, v))
    print('n=%2d trees with a vertex never at 0: %d (%d vertices); refined statement fails: %d %s' % (
        m + 1, trees_bad, nv, len(refined_bad), ('[%s] v=%d' % (fmt(refined_bad[0][0]), refined_bad[0][1])) if refined_bad else ''))
