"""Rebuilds the table of notes/shift_order.md from per-tree counts by pathmin.cpp; brute force to 8 nodes.
python3 check12.py <pathmin binary> [top=12] [dump.json]"""
import sys, subprocess, json
from itertools import permutations
from trees import *

def shifts(g):
    """every tree shift of g: x, y joined by a path with bare inner nodes; y's other neighbours move to x"""
    n = len(g)
    for x in range(n):
        for first in g[x]:
            prev, y = x, first
            while True:
                if len(g[x]) > 1 and len(g[y]) > 1:
                    h = [list(a) for a in g]
                    for w in g[y]:
                        if w != prev:
                            h[y].remove(w); h[x].append(w); h[w][h[w].index(y)] = x
                    yield x, y, h
                if len(g[y]) != 2:
                    break
                prev, y = y, [w for w in g[y] if w != prev][0]

def main():
    binary = sys.argv[1]; top = int(sys.argv[2]) if len(sys.argv) > 2 else 12
    T = all_trees(top); N = {}
    for n in range(4, top + 1):
        inp = "".join(line(s) + "\n" for s in T[n])
        out = subprocess.run([binary, "0"], input=inp, capture_output=True, text=True, check=True).stdout.split("\n")
        N.update({s: int(out[i].split()[0]) for i, s in enumerate(T[n])})
        if n <= 8:
            for s in T[n]:
                g = tree(s); E = [(a, b) for a in range(n) for b in g[a] if a < b]
                bf = sum(len({abs(p[a] - p[b]) for a, b in E}) == n - 1 for p in permutations(range(n)))
                assert bf == N[s], (s, bf, N[s])
        edges = set(); best = {}
        for s in T[n]:
            for x, y, h in shifts(tree(s)):
                t = canon(h)
                if t != s:
                    edges.add((s, t))
        low = sum(N[t] < N[s] for s, t in edges)
        for s, t in edges:
            best[t] = max(best.get(t, 0), N[s] <= 10**18 and N[t] / N[s])
        # a good predecessor: a shift s -> t with N(s) <= N(t)
        stuck = sum(1 for t, b in best.items() if b < 1)
        none = len(T[n]) - len(best)
        m = min(N[s] for s in T[n])
        print(n, "trees", len(T[n]), "shifts", len(edges), "lower", low, "no good predecessor", stuck,
              "none at all", none, "least", m, "trees at least", sum(N[s] == m for s in T[n]), "path", N[path(n)], flush=True)
    if len(sys.argv) > 3:
        json.dump(N, open(sys.argv[3], "w"))

if __name__ == "__main__":
    main()
