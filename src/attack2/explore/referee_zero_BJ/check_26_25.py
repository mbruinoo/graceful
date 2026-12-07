"""2.6: D(a,1) + k legs of length 2 at w, labelling built by the one-gap move at cut p=2 (own implementation).
2.5: on all trees n <= N, every failing non-leaf vertex is the centre of a D(a,b) (Z deg), and every failing
vertex is a D' end (Z)."""
import sys
from core import is_graceful, all_trees, carry, remove_vertices

A, K, N = (int(x) for x in sys.argv[1:4]) if len(sys.argv) > 3 else (30, 30, 10)

bad = cnt = 0
for a in range(1, A + 1):
    m = a + 3
    for k in range(1, K + 1):
        # D(a,1): vertices w, c1, c2, leaves; labels: c1=0 leaves 4..m, c2=1, its leaf 2, w=3
        adj = [[] for _ in range(3)]
        f = [3, 0, 1]

        def edge(x, y):
            adj[x].append(y)
            adj[y].append(x)
        edge(0, 1); edge(0, 2)
        for lab in range(4, m + 1):
            adj.append([]); f.append(lab); edge(1, len(adj) - 1)
        adj.append([]); f.append(2); edge(2, len(adj) - 1)
        assert is_graceful(adj, f)
        # move: cut p=2, gap width 2k
        p, W = 2, 2 * k
        g = [x + W if x >= p else x for x in f]
        gu = g[0]
        cells = list(range(p, p + W))
        for i in range(k):
            lo, hi = cells[i], cells[W - 1 - i]
            near = lo if (gu - lo) % 2 == 0 else hi  # cell at even distance from u joins u
            far = hi if near == lo else lo
            adj.append([]); g.append(near); edge(0, len(adj) - 1)
            x = len(adj) - 1
            adj.append([]); g.append(far); edge(x, len(adj) - 1)
        cnt += 1
        if not is_graceful(adj, g):
            bad += 1
            print("2.6 FAIL", a, k)
print(f"2.6: {cnt} cases (a<={A}, k<={K}), failures {bad}")


def is_D_centre(adj, v):
    if len(adj[v]) != 2:
        return False
    c1, c2 = adj[v]
    for c in (c1, c2):
        others = [y for y in adj[c] if y != v]
        if not others or any(len(adj[y]) != 1 for y in others):
            return False
    return len(adj) == 3 + sum(len(adj[c]) - 1 for c in (c1, c2))


zdeg_bad = z_bad = fails = 0
for n in range(2, N + 1):
    for adj in all_trees(n):
        for v in range(n):
            if carry(adj, v, 0) is not None:
                continue
            fails += 1
            if len(adj[v]) != 1:
                if not is_D_centre(adj, v):
                    zdeg_bad += 1; print("Zdeg FAIL", adj, v)
                continue
            # walk pendant path to first vertex of degree != 2
            prev, cur, path = v, adj[v][0], [v]
            while len(adj[cur]) == 2:
                path.append(cur)
                prev, cur = cur, [y for y in adj[cur] if y != prev][0]
            R, idx = remove_vertices(adj, set(path))
            if len(adj[cur]) != 3 or not is_D_centre(R, idx[cur]):
                z_bad += 1; print("Z FAIL", adj, v)
print(f"2.5 data: n<={N}: failing vertices {fails}, non-D-centre non-leaf failures {zdeg_bad}, non-D'-end failures {z_bad}")
