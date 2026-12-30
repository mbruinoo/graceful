"""All trees with up to MAXE edges: which have no listed piece (direct search)?  Each one gets a
gracious labelling (nodes 0..m once, every edge = up - down, edges 1..m once), checked; such a
labelling is k-gracious for every k.  Exits 2 if a tree with K or more edges has no listed piece."""
import sys
from common import load
from direct import Tree, Pieces

def code(adj):
    n = len(adj)
    deg = [len(a) for a in adj]; layer = [i for i in range(n) if deg[i] <= 1]; left = n
    while left > 2:
        left -= len(layer); nxt = []
        for v in layer:
            for w in adj[v]:
                deg[w] -= 1
                if deg[w] == 1: nxt.append(w)
        layer = nxt
    def enc(v, p):
        return '(' + ''.join(sorted(enc(w, v) for w in adj[v] if w != p)) + ')'
    return min(enc(c, -1) for c in layer)

def all_trees(maxn):
    level = {'()': [[]]}
    yield from level.values()
    for n in range(2, maxn + 1):
        new = {}
        for adj in level.values():
            for v in range(n - 1):
                a = [list(x) for x in adj]; a[v].append(n - 1); a.append([v])
                new.setdefault(code(a), a)
        level = new
        yield from level.values()

def gracious(adj):
    """backtracking: place nodes in search order; returns (colour, labels) or None"""
    m = len(adj) - 1
    order, par = [0], [-1] * (m + 1)
    for v in order:
        for w in adj[v]:
            if w != par[v]:
                par[w] = v; order.append(w)
    for c0 in (0, 1):
        col = [c0] * (m + 1)
        for v in order[1:]: col[v] = 1 - col[par[v]]
        lab = [None] * (m + 1); un = set(); ue = set()
        def go(i):
            if i == m + 1: return True
            v = order[i]
            for x in range(m + 1):
                if x in un: continue
                e = None
                if i:
                    e = x - lab[par[v]] if col[v] else lab[par[v]] - x
                    if e <= 0 or e in ue: continue
                lab[v] = x; un.add(x); ue.add(e)
                if go(i + 1): return True
                un.remove(x); ue.discard(e)
            return False
        if go(0):
            assert sorted(lab) == list(range(m + 1))
            es = []
            for v in range(m + 1):
                for w in adj[v]:
                    if col[v] == 1:
                        assert col[w] == 0
                        es.append(lab[v] - lab[w])
            assert sorted(es) == list(range(1, m + 1))
            return col, lab
    return None

if __name__ == '__main__':
    k, maxe = int(sys.argv[1]), int(sys.argv[2])
    import os
    P = Pieces(load(os.environ.get('CERT') or '../cert_k%d.jsonl.gz' % k))
    cnt = {}; total = 0; bad = 0
    for adj in all_trees(maxe + 1):
        total += 1
        if P.find(Tree(adj)) is None:
            m = len(adj) - 1
            cnt[m] = cnt.get(m, 0) + 1
            r = gracious(adj)
            bad += m >= k
            if m >= k or r is None:
                print('  survivor', m, 'edges', code(adj), 'labels', r and r[1])
            assert r is not None
    print('k=%d: %d trees with <= %d edges; without listed piece, by edges: %s; all have checked gracious labellings'
          % (k, total, maxe, cnt))
    if bad:
        print('(B) small k=%d FAILS: %d trees with %d or more edges have no listed piece' % (k, bad, k))
        sys.exit(2)
    print('(B) small k=%d passes' % k)
