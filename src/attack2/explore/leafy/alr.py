# For each placement q of T0: all placements reachable by inserting exactly one leaf on every original vertex;
# which of them have every leaf removable (ALR)?  Report per tree T0.
import sys
from functools import lru_cache
from corona import placements, inserts
from corona2 import removable_leaves
from scan2 import canon
import networkx as nx
def leaves(a):
    m = len(a); deg = [0]*(m+1)
    for d in range(1, m+1): deg[a[d-1]] += 1; deg[a[d-1]+d] += 1
    return [v for v in range(m+1) if deg[v] == 1]
def alr(a): return set(leaves(a)) == set(removable_leaves(a))
@lru_cache(maxsize=None)
def finals(a, need):
    if need == 0: return frozenset([a])
    out = set()
    for g, r, t, b in inserts(a):
        if need >> t & 1:
            low = need & ((1 << g) - 1); high = need >> g
            nn = (low | (high << (g + 1))) & ~(1 << (t + 1 if t >= g else t))
            out |= finals(b, nn)
    return frozenset(out)
if __name__ == '__main__':
    for n0 in range(2, int(sys.argv[1]) + 1):
        per = {}
        for a in placements(n0):
            F = finals(a, (1 << n0) - 1)
            k = canon(nx.Graph([(a[d-1], a[d-1]+d) for d in range(1, n0)]))
            e = per.setdefault(k, [0, 0, 0, None])
            e[0] += 1; e[1] += bool(F); has = any(alr(b) for b in F); e[2] += has
            if has and e[3] is None: e[3] = (a, [b for b in F if alr(b)][0])
        print(f'n0={n0}: trees {len(per)}; with an ALR corona from some q: {sum(1 for e in per.values() if e[2])}; '
              f'placements q with ALR corona {sum(e[2] for e in per.values())}/{sum(e[0] for e in per.values())}')
        for k, e in per.items():
            if not e[2]: print('   no ALR corona:', k)
        sys.stdout.flush()
