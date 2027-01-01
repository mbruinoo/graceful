#!/usr/bin/env python3
"""Job lines for partners.cpp.  jobs.py trees n1 n2 [pool] | jobs.py path n | jobs.py tight n
trees: every tree, one job per leaf up to symmetry (pool: one job per tree, all leaves together).
id = 100*tree index + leaf; the tree list is networkx.nonisomorphic_trees."""
import sys, networkx as nx
def code(T, v, p=None):
    return "(" + "".join(sorted(code(T, u, v) for u in T[v] if u != p)) + ")"
def line(i, T, ys):
    E = " ".join(f"{a} {b}" for a, b in T.edges())
    return f"{i} {len(T)} {E} {len(ys)} " + " ".join(map(str, ys))
def leaves(T):
    return [v for v in T if T.degree(v) == 1]
if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "path":
        n = int(sys.argv[2]); print(line(0, nx.path_graph(n), [n - 1]))
    else:
        for n in range(int(sys.argv[2]), int(sys.argv[3]) + 1):
            for i, T in enumerate(nx.nonisomorphic_trees(n)):
                if "pool" in sys.argv:
                    print(line(100 * i, T, leaves(T))); continue
                seen = set()
                for y in leaves(T):
                    c = code(T, y)
                    if c not in seen:
                        seen.add(c); print(line(100 * i + y, T, [y]))
