"""Where does the gap go? u at label 0, k legs. For each graceful g (0 at v) list the working gap positions p,
with: N0 = labels adjacent to 0, c(p) = number of old brackets crossing p. Test simple predictors."""
import sys, collections, random
import networkx as nx
from own_few import legs, gracefuls
m = int(sys.argv[1]); k = int(sys.argv[2]); w = 2*k; n = m+w
stat = collections.Counter(); samples = []; tot = 0
for T in nx.nonisomorphic_trees(m+1):
    for v in T.nodes:
        for g in gracefuls(T, v, m):
            tot += 1; work = []
            for p in range(1, m+2):
                st = lambda x: x if x < p else x+w
                D = {abs(st(g[a])-st(g[b])) for a, b in T.edges}
                if len(D) < m: continue
                if legs(set(range(p, p+w)), set(range(1, n+1))-D) is not None: work.append(p)
            cross = {p: sum(1 for a, b in T.edges if (g[a] < p) != (g[b] < p)) for p in range(1, m+2)}
            E = sorted((min(g[a], g[b]), max(g[a], g[b])) for a, b in T.edges)
            if work:
                stat["some"] += 1
                stat["min p = %d" % min(work)] += 1
                best = max(range(1, m+1), key=lambda p: (cross[p], -p))
                stat["lowest max-crossing p works"] += best in work
                stat["p=2 works"] += 2 in work; stat["p=1 works"] += 1 in work
                stat["works & edge 0-1 present"] += (0, 1) in E
            else: stat["none; edge 0-1 present: %s" % ((0, 1) in E)] += 1
            stat["edge 0-1 present"] += (0, 1) in E
            if random.random() < 0.004: samples.append((E, work, [cross[p] for p in range(1, m+2)]))
print("labellings", tot); [print("  ", a, b) for a, b in sorted(stat.items())]
for s in samples[:12]: print(s)
