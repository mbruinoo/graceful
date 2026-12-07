"""Checks of 2.1, 2.2(a), 2.2(b), 2.5 consistency and 2.7 on all trees with n <= N."""
import sys
from core import all_trees, carry, is_graceful, remove_vertices, add_path, canon

N = int(sys.argv[1]) if len(sys.argv) > 1 else 9


def rooted(adj, v):
    def enc(x, p):
        return "(" + "".join(sorted(enc(y, x) for y in adj[x] if y != p)) + ")"
    return enc(v, -1)


cache = {}


def c0(adj, v):
    key = (canon(adj), rooted(adj, v))
    if key not in cache:
        f = carry(adj, v, 0)
        if f is not None:
            assert is_graceful(adj, f) and f[v] == 0
        cache[key] = f is not None
    return cache[key]


stats = dict(peel=0, peel_bad=0, a=0, a_bad=0, b=0, b_bad=0, l27=0, l27_bad=0, l27_noR=0)
for n in range(2, N + 1):
    trees = all_trees(n)
    fails = set()
    for adj in trees:
        for v in range(n):
            if not c0(adj, v):
                fails.add((canon(adj), rooted(adj, v)))
    print(f"n={n}: trees={len(trees)} failing rooted orbits={len(fails)}")
    for adj in trees:
        for v in range(n):
            if len(adj[v]) != 1:
                continue
            w = adj[v][0]
            R, idx = remove_vertices(adj, {v})
            # 2.1
            lhs = c0(adj, v)
            rhs = c0(R, idx[w])
            stats['peel'] += 1
            if lhs != rhs:
                stats['peel_bad'] += 1
                print("2.1 FAIL", adj, v)
            # 2.2(a)
            stats['a'] += 1
            if lhs and not c0(adj, w):
                stats['a_bad'] += 1
                print("2.2a FAIL", adj, v)
            # 2.2(b): walk along every admissible pendant path
            path = [v]
            prev, cur = v, w
            while True:
                path.append(cur)
                # path = p0..pL with cur = pL; interior p1..p_{L-1} have degree 2
                S = set(path[:-1])
                R2, idx2 = remove_vertices(adj, S)
                stats['b'] += 1
                if c0(adj, v) != c0(R2, idx2[cur]):
                    stats['b_bad'] += 1
                    print("2.2b FAIL", adj, path)
                if len(adj[cur]) != 2:
                    break
                nxt = [y for y in adj[cur] if y != prev][0]
                prev, cur = cur, nxt
            # 2.7: deg p1 = 2, p2 exists
            if len(adj[w]) == 2:
                p1 = w
                p2 = [y for y in adj[p1] if y != v][0]
                R3, idx3 = remove_vertices(adj, {v, p1})
                g = carry(R3, idx3[p2], 1)
                if g is None:
                    stats['l27_noR'] += 1
                    continue
                T2, (x, y) = add_path(adj, v, 2)
                M = len(T2) - 1
                f = [None] * len(T2)
                f[v], f[p1], f[x], f[y] = 0, M, M - 1, 1
                for old, new in idx3.items():
                    f[old] = g[new] + 2
                stats['l27'] += 1
                if not is_graceful(T2, f):
                    stats['l27_bad'] += 1
                    print("2.7 FAIL", adj, v)
print(stats)
