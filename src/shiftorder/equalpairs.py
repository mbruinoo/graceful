"""First moment: pairs of edges of equal length when 0..n-1 are placed at random on the nodes.
E = dis*(all pairs) - (dis-adj)*(pairs sharing a node).  Checks the two closed counts, and the formula by brute force."""
from fractions import Fraction
from itertools import permutations, combinations
from trees import *

def adj_dis(n):
    adj = Fraction(2 * sum(min(v, n - 1 - v) for v in range(n)), n * (n - 1) * (n - 2))
    dis = Fraction(4 * sum((n - d) * (n - d - 1) - 2 * max(0, n - 2 * d) for d in range(1, n)), n * (n - 1) * (n - 2) * (n - 3))
    return adj, dis

if __name__ == "__main__":
    for n in range(4, 201):
        a, d = adj_dis(n)
        assert d > a, n
    for n in range(4, 9):
        a, d = adj_dis(n)
        for s in all_trees(n)[n]:
            g = tree(s); E = [(u, v) for u in range(n) for v in g[u] if u < v]
            S = sum(len(x) * (len(x) - 1) // 2 for x in g)
            tot = cnt = 0
            for p in permutations(range(n)):
                L = [abs(p[u] - p[v]) for u, v in E]
                tot += sum(x == y for x, y in combinations(L, 2)); cnt += 1
            assert Fraction(tot, cnt) == d * ((n - 1) * (n - 2) // 2) - (d - a) * S, s
        print("n=%d adj %s dis %s: formula agrees on all trees" % (n, a, d))
    print("dis > adj for every n in 4..200")
