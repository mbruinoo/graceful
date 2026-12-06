# For a fixed permutation sigma of [1,n], which p (q = n-p) admit a type choice?
import networkx as nx
def types(sig, p):
    n = len(sig); q = n - p
    G = nx.Graph(); cols = []
    for c in range(1, n+1):
        t = sig[c-1]; d = abs(t - c); s = abs(2*(t + c) - (2*n + 3))
        G.add_node(("c", c)); cols.append(("c", c))
        if 1 <= d <= p: G.add_edge(("c", c), ("d", d))
        if s <= 2*q - 1: G.add_edge(("c", c), ("s", s))
    M = nx.bipartite.maximum_matching(G, top_nodes=cols) if G.number_of_edges() else {}
    if sum(1 for c in cols if c in M) < n: return None
    return "".join("d" if M[("c", c)][0] == "d" else "s" for c in range(1, n+1))
fams = {
 "fold": lambda n: [n+2-2*c if 2*c <= n+1 else 2*c-n-1 for c in range(1, n+1)] if n % 2 == 0 else None,
 "fold2": lambda n: sorted(range(2, n+1, 2), reverse=True) + list(range(1, n+1, 2)),
 "fold3": lambda n: sorted(range(1, n+1, 2), reverse=True) + list(range(2, n+1, 2)),
 "fold4": lambda n: list(range(2, n+1, 2)) + sorted(range(1, n+1, 2), reverse=True),
 "fold5": lambda n: list(range(1, n+1, 2)) + sorted(range(2, n+1, 2), reverse=True),
 "rev": lambda n: list(range(n, 0, -1)),
 "id": lambda n: list(range(1, n+1)),
}
for k in range(2, 6):
    for off in (1, 2):
        fams["mul%d_%d" % (k, off)] = (lambda k, off: lambda n: [k*c % (n+off) for c in range(1, n+1)])(k, off)
        fams["neg%d_%d" % (k, off)] = (lambda k, off: lambda n: [(-k*c) % (n+off) for c in range(1, n+1)])(k, off)
for name, f in fams.items():
    row = []
    for n in range(1, 31):
        sig = f(n)
        if sig is None or sorted(sig) != list(range(1, n+1)): row.append("-"); continue
        ok = [p for p in range(0, n) if types(sig, p)]
        row.append(str(len(ok)) if len(ok) < n else "A")
    print("%8s" % name, " ".join(row))
