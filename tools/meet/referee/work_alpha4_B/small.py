#!/usr/bin/env python3
"""Reader B: the words the walk refused up to 27 nodes.  Sorts them into parity words and others, groups the others into
trees, and settles each tree by complete search (every alpha-labelling found is tested from the definition).
Usage: small.py missed27.txt"""
import sys, collections
from check import tree
def adj(word):
    colour, edges, spine = tree(word, True)
    a = [[] for _ in colour]
    for x, y in edges: a[x].append(y); a[y].append(x)
    return colour, edges, a
def parity(word):
    colour, edges, a = adj(word)
    m = len(edges); size = [colour.count(0), colour.count(1)]
    for c in (0, 1):                      # colour c all even, the other all odd
        if all(len(a[v]) % 2 == (0 if colour[v] == c else 1) for v in range(len(a))):
            if (m*(m-1)//2 + size[1-c]*(size[1-c]-1)//2) % 2: return True
    return False
def canon(a):
    n = len(a); deg = [len(x) for x in a]; layer = [v for v in range(n) if deg[v] <= 1]; left = n
    while left > 2:
        left -= len(layer); new = []
        for v in layer:
            for u in a[v]:
                deg[u] -= 1
                if deg[u] == 1: new.append(u)
        layer = new
    def enc(v, p): return '(' + ''.join(sorted(enc(u, v) for u in a[v] if u != p)) + ')'
    return min(enc(c, None) for c in layer)
def search(word, limit=None):
    """own numbers node by node in breadth-first order; edge sums must be distinct (hence 0..m-1 once each)"""
    colour, edges, a = adj(word)
    n = len(a); m = n-1; size = [colour.count(0), colour.count(1)]
    start = max(range(n), key=lambda v: len(a[v])); order = [start]; par = {start: None}
    for v in order:
        for u in sorted(a[v], key=lambda u: -len(a[u])):
            if u not in par: par[u] = v; order.append(u)
    f = [None]*n; used = [set(), set()]; sums = set()
    def go(i):
        if i == n: return True
        v = order[i]; c = colour[v]
        for x in range(size[c]):
            if x in used[c]: continue
            if par[v] is not None:
                s = x + f[par[v]]
                if s in sums: continue
                sums.add(s)
            f[v] = x; used[c].add(x)
            # the extreme sums must still be reachable
            ok = True
            if i & 1 == 0 or i == n-1:
                free = [[y for y in range(size[k]) if y not in used[k]] for k in (0, 1)]
                for t in (0, m-1):
                    if t in sums: continue
                    if not any((f[p] is not None and f[q] is None and 0 <= t-f[p] < size[colour[q]] and t-f[p] not in used[colour[q]]) or
                               (f[p] is None and f[q] is None and any(t-y in free[colour[q]] for y in free[colour[p]]))
                               for e in edges for p, q in (e, e[::-1])): ok = False; break
            if ok and go(i+1): return True
            used[c].discard(x); f[v] = None
            if par[v] is not None: sums.discard(s)
        return False
    if not go(0): return None
    assert all(sorted(f[v] for v in range(n) if colour[v] == k) == list(range(size[k])) for k in (0, 1))
    assert sorted(f[x]+f[y] for x, y in edges) == list(range(m))
    return f
if __name__ == '__main__':
    words = [l.split() for l in open(sys.argv[1])]
    par = [w for w, n in words if parity(w)]; rest = [(w, int(n)) for w, n in words if not parity(w)]
    print(len(words), 'refused:', len(par), 'parity words,', len(rest), 'others')
    trees = collections.OrderedDict()
    for w, n in sorted(rest, key=lambda t: (t[1], t[0])): trees.setdefault(canon(adj(w)[2]), []).append(w)
    none, some = [], []
    for ws in trees.values():
        (some if search(ws[0]) else none).append(ws)
    print(len(trees), 'different trees among the others;', len(some), 'have an alpha-labelling,', len(none), 'have none')
    print('none, nodes:', sorted(collections.Counter(len(adj(ws[0])[2]) for ws in none).items()))
    print('labelled, nodes:', sorted(collections.Counter(len(adj(ws[0])[2]) for ws in some).items()))
    open('exceptions_B.txt', 'w').write(''.join('%d %s\n' % (len(adj(ws[0])[2]), ' '.join(sorted(ws))) for ws in none))
