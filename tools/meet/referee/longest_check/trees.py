"""All free trees on n nodes, by adding a leaf and keeping one of each centre-rooted code."""
def adj(n, edges):
    a = [[] for _ in range(n)]
    for u, v in edges:
        a[u].append(v); a[v].append(u)
    return a

def code(a):
    n = len(a)
    deg = [len(x) for x in a]
    layer = [i for i in range(n) if deg[i] <= 1]
    left = n
    while left > 2:
        left -= len(layer); nxt = []
        for u in layer:
            for v in a[u]:
                deg[v] -= 1
                if deg[v] == 1: nxt.append(v)
        layer = nxt
    def f(u, p):
        return '(' + ''.join(sorted(f(v, u) for v in a[u] if v != p)) + ')'
    return min(f(c, -1) for c in layer)

_cache = {2: [[(0, 1)]]}
def trees(n):
    if n not in _cache:
        seen, out = set(), []
        for e in trees(n - 1):
            for u in range(n - 1):
                f = e + [(u, n - 1)]
                c = code(adj(n, f))
                if c not in seen:
                    seen.add(c); out.append(f)
        _cache[n] = out
    return _cache[n]
