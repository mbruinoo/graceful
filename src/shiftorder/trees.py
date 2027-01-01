"""All trees on n nodes, and a canonical form. Own code (no networkx).  Nodes 0..n-1."""
def adj_of(n, E):
    g = [[] for _ in range(n)]
    for a, b in E:
        g[a].append(b); g[b].append(a)
    return g

def canon(g):
    n = len(g); deg = [len(x) for x in g]; layer = [i for i in range(n) if deg[i] <= 1]; left = n
    while left > 2:
        left -= len(layer); nx = []
        for v in layer:
            for u in g[v]:
                deg[u] -= 1
                if deg[u] == 1:
                    nx.append(u)
        layer = nx
    def code(v, p):
        return "(" + "".join(sorted(code(u, v) for u in g[v] if u != p)) + ")"
    return min(code(c, -1) for c in layer)

def parents(s):
    """parent list (node i>0 has parent < i) of the tree written as a bracket string"""
    par, stack = [], []
    for ch in s:
        if ch == "(":
            par.append(stack[-1] if stack else -1); stack.append(len(par) - 1)
        else:
            stack.pop()
    return par[1:]

def tree(s):
    P = parents(s)
    return adj_of(len(P) + 1, [(p, i + 1) for i, p in enumerate(P)])

def line(s):
    P = parents(s)
    return " ".join(map(str, [len(P) + 1] + P))

def all_trees(top):
    """{n: sorted list of canonical strings}, n = 2..top, by adding a leaf"""
    out = {2: [canon([[1], [0]])]}
    for n in range(3, top + 1):
        seen = set()
        for s in out[n - 1]:
            g = tree(s)
            for w in range(n - 1):
                h = [list(x) for x in g]; h[w].append(n - 1); h.append([w])
                seen.add(canon(h))
        out[n] = sorted(seen)
    return out

def path(n):
    return canon(adj_of(n, [(i, i + 1) for i in range(n - 1)]))
