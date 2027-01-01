"""Which moves take a tree to one with no more graceful labellings?  Needs the counts dumped by check12.py.
python3 moves.py N14.json [top]
Moves, each from a tree other than the path: a shift undone (to a predecessor), one leaf moved anywhere,
"either" = neither of those two,
one leaf moved to the end of another leg (onto another leaf), a shortest leg's leaf moved to the longest."""
import sys, json
from trees import *
from check12 import shifts

def leglen(g, y):
    prev, u, k = y, g[y][0], 1
    while len(g[u]) == 2:
        prev, u, k = u, [w for w in g[u] if w != prev][0], k + 1
    return k

def moved(g, y, z):
    h = [list(a) for a in g]
    w = h[y][0]; h[w].remove(y); h[y] = [z]; h[z].append(y)
    return h

def main():
    N = json.load(open(sys.argv[1])); top = int(sys.argv[2]) if len(sys.argv) > 2 else 99
    T = all_trees(min(top, max(len(parents(s)) + 1 for s in N)))
    for n in sorted(T):
        if n < 7:
            continue
        P = path(n); pred = {}
        for s in T[n]:
            for x, y, h in shifts(tree(s)):
                t = canon(h)
                if t != s:
                    pred.setdefault(t, set()).add(s)
        bad = {k: [] for k in ("shift", "leaf", "leafleaf", "shortlong")}
        for s in T[n]:
            if s == P:
                continue
            g = tree(s); leaves = [v for v in range(n) if len(g[v]) == 1]
            if not any(N[a] <= N[s] for a in pred.get(s, ())):
                bad["shift"].append(s)
            def ok(pairs):
                for y, z in pairs:
                    t = canon(moved(g, y, z))
                    if t != s and N[t] <= N[s]:
                        return True
                return False
            if not ok((y, z) for y in leaves for z in range(n) if z != y and z != g[y][0]):
                bad["leaf"].append(s)
            if not ok((y, z) for y in leaves for z in leaves if z != y):
                bad["leafleaf"].append(s)
            L = {v: leglen(g, v) for v in leaves}
            if not ok((y, z) for y in leaves for z in leaves if z != y and L[y] == min(L.values()) and L[z] == max(L[v] for v in leaves if v != y)):
                bad["shortlong"].append(s)
        bad["either"] = [s for s in bad["shift"] if s in bad["leaf"]]
        R = sorted((N[s], s) for s in T[n])
        second = R[1]
        g = tree(second[1]); legs = sorted(leglen(g, v) for v in range(n) if len(g[v]) == 1)
        print("n=%d path %d second %d (x%.3f) legs %s leaves %d | trees with no such move:" % (n, N[P], second[0], second[0] / N[P], legs, len(legs)),
              {k: len(v) for k, v in bad.items()}, {k: v[:2] for k, v in bad.items() if v and k in ("shift", "leaf", "either")}, flush=True)

if __name__ == "__main__":
    main()
