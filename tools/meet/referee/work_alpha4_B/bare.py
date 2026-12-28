#!/usr/bin/env python3
"""A second complete search with no pruning beyond distinct sums, for the trees small.py says have none."""
import sys
from small import adj
def bare(word):
    colour, edges, a = adj(word); n = len(a); size = [colour.count(0), colour.count(1)]
    order = [0]; par = {0: None}
    for v in order:
        for u in a[v]:
            if u not in par: par[u] = v; order.append(u)
    f = [None]*n; used = [set(), set()]; sums = set()
    def go(i):
        if i == n: return True
        v = order[i]; c = colour[v]
        for x in range(size[c]):
            if x in used[c]: continue
            s = None if par[v] is None else x + f[par[v]]
            if s is not None and s in sums: continue
            f[v] = x; used[c].add(x); sums.add(s)
            if go(i+1): return True
            used[c].discard(x); sums.discard(s)
        return False
    return go(0)
if __name__ == '__main__':
    bad = 0
    for line in open(sys.argv[1]):
        w = line.split()[1]
        if bare(w): bad += 1; print('HAS a labelling:', w)
    print(sum(1 for _ in open(sys.argv[1])), 'trees checked,', bad, 'disagree')
