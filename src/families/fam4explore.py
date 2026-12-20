import sys, itertools
from search import search
def tree(a, b, L):
    par = {'A': 'w', 'B': 'w'}
    prev = 'w'
    for i in range(1, L + 1): par['p%d' % i] = prev; prev = 'p%d' % i
    for i in range(1, a + 1): par['x%d' % i] = 'A'
    for i in range(1, b + 1): par['y%d' % i] = 'B'
    return par
def orders(a, b, L):
    P = ['p%d' % i for i in range(L, 0, -1)]
    X = ['x%d' % i for i in range(1, a + 1)]; Y = ['y%d' % i for i in range(1, b + 1)]
    yield 'path,w,A,X,B,Y', P + ['w', 'A'] + X + ['B'] + Y
    yield 'path,w,B,A,Y,X', P + ['w', 'B', 'A'] + Y + X
    yield 'w,A,X,B,Y,path', ['w', 'A'] + X + ['B'] + Y + ['p%d' % i for i in range(1, L + 1)]
    yield 'A,X,w,B,Y,path', ['A'] + X + ['w', 'B'] + Y + ['p%d' % i for i in range(1, L + 1)]
def mk(order, par):
    # start = first vertex with its neighbour that comes second (must be adjacent)
    u, v = order[0], order[1]
    steps = [[(x, par[x] if par.get(x) in order[:i + 2] else None)] for i, x in enumerate(order[2:])]
    return [u, v], steps
def topar(par, order):
    # re-root: parent = neighbour earlier in order
    adj = {}
    for c, p in par.items(): adj.setdefault(c, []).append(p); adj.setdefault(p, []).append(c)
    idx = {v: i for i, v in enumerate(order)}; P = {}
    for v in order[1:]:
        e = [u for u in adj[v] if idx[u] < idx[v]]; assert len(e) == 1, (v, e); P[v] = e[0]
    return P
if __name__ == '__main__':
    N = int(sys.argv[1]); LM = int(sys.argv[2])
    for name in [o[0] for o in orders(1, 1, 2)]:
        res = []
        for a in range(1, N + 1):
            for b in range(1, N + 1):
                for L in range(2, LM + 1):
                    o = dict(orders(a, b, L))[name]; P = topar(tree(a, b, L), o)
                    steps = [[(v, P[v])] for v in o[2:]]
                    r = search([o[0], o[1]], steps, P, first=True)
                    if not r: r = search([o[1], o[0]], steps, P, first=True)
                    res.append((a, b, L, bool(r)))
        print(name, sum(x[3] for x in res), '/', len(res), [x[:3] for x in res if not x[3]][:8])
