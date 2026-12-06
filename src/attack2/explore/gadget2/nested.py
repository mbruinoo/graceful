# pi = composition of q-1 rotations by +-1 on nested intervals; check design via matching (types free).
import sys, itertools
import networkx as nx
def ok_design(pi, n, p, q):
    # columns c: d-value |c+pi(c)-(n+1)|, class k of jump j=pi(c)-c: k=j if j>=0 else -j-1
    G = nx.Graph(); cols = [("c", c) for c in range(1, n+1)]
    for c in range(1, n+1):
        G.add_node(("c", c))
        d = abs(c + pi[c] - n - 1); j = pi[c] - c; k = j if j >= 0 else -j - 1
        if 1 <= d <= p: G.add_edge(("c", c), ("d", d))
        if k < q: G.add_edge(("c", c), ("s", k))
    M = nx.bipartite.maximum_matching(G, top_nodes=cols)
    return all(c in M for c in cols)
def rot(n, s, e, sgn):
    r = {c: c for c in range(1, n+1)}
    for c in range(s, e+1):
        if sgn > 0: r[c] = c + 1 if c < e else s
        else: r[c] = c - 1 if c > s else e
    return r
def compose(f, g):  # f after g
    return {c: f[g[c]] for c in g}
if __name__ == "__main__":
    q = int(sys.argv[1]); P = int(sys.argv[2])
    for p in range(0, P+1):
        n = p + q; found = None
        def rec(depth, lo, hi, pi, desc):
            global found
            if found: return
            if depth == q - 1:
                if ok_design(pi, n, p, q): found = desc
                return
            for s in range(lo, hi+1):
                for e in range(s+1, hi+1):
                    for sg in (1, -1):
                        rec(depth+1, s, e, compose(rot(n, s, e, sg), pi), desc + [(s, e, sg)])
                        if found: return
        rec(0, 1, n, {c: c for c in range(1, n+1)}, [])
        print(p, q, found, flush=True)
