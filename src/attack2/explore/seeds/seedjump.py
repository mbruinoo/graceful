# seedjump.py : for each seed (stuck core) given as brackets, list the single jumps (move one bracket to another position
# of the same length, result a tree) and say whether the result is buildable (core = one edge) and whether the tree changed.
import sys, networkx as nx
def core(E):
    E = [tuple(e) for e in E]; ch = True
    while ch and len(E) > 1:
        ch = False; deg = {}
        for a, b in E: deg[a] = deg.get(a, 0) + 1; deg[b] = deg.get(b, 0) + 1
        for (a, b) in E:
            for v in (a, b):
                if deg[v] != 1: continue
                r = b - a
                if all(((x < v < y) == (y - x > r)) for (x, y) in E if (x, y) != (a, b)):
                    E = [(x - (x > v), y - (y > v)) for (x, y) in E if (x, y) != (a, b)]; ch = True; break
            if ch: break
    return len(E) + 1
seeds = {'5-path seed': '1-2 2-4 0-3 0-4', '6-vertex seed 3': '2-3 1-3 2-5 0-4 0-5', '6-vertex seed 4': '3-4 1-3 2-5 0-4 0-5',
         '6-vertex seed 5': '1-2 2-4 0-3 1-5 0-5', '6-vertex seed 6': '2-3 2-4 0-3 1-5 0-5', '7-vertex seed (two forks)': '4-5 2-4 3-6 0-4 1-6 0-6'}
for name, s in seeds.items():
    E = [tuple(map(int, t.split('-'))) for t in s.split()]; m = len(E); T0 = nx.Graph(E); res = []
    for i, (a, b) in enumerate(E):
        d = b - a
        for a2 in range(0, m - d + 1):
            if a2 == a: continue
            F = E[:i] + [(a2, a2 + d)] + E[i + 1:]; G = nx.Graph(F)
            if G.number_of_nodes() == m + 1 and nx.is_tree(G): res.append((d, a, a2, core(F), nx.is_isomorphic(G, T0)))
    good = [r for r in res if r[3] == 2]
    print(f"{name} [{s}]: core {core(E)}; single jumps {len(res)}; to a buildable placement {len(good)}, of which same tree {sum(r[4] for r in good)}")
    for d, a, a2, c, same in good[:4]: print(f"     bracket {d}: {a}-{a+d} -> {a2}-{a2+d}  ({'same tree' if same else 'tree changes'})")
