"""Second method for a single tree, sharing no code with solve.h or enum.cpp.
Give numbers to the nodes that are not leaves (all choices), then deal the remaining numbers,
in increasing order, to the parents of the leaves. Leaves of one parent are counted once and
multiplied by k!. Usage: confirm.py  (runs the cases listed at the bottom)."""
from itertools import permutations
from math import factorial


def L(parent):
    """parent[i] for nodes 1..; node 0 is the root of T. Returns labellings of T + leaf at 0, 0 on node 0."""
    par = [None] + parent + [0]                 # last node is the spare leaf
    n = len(par); m = n - 1
    kids = [0] * n
    for i in range(1, n):
        kids[par[i]] += 1
    inner = [i for i in range(n) if i == 0 or kids[i] > 0]
    leaves = {}
    for i in range(1, n):
        if kids[i] == 0:
            leaves[par[i]] = leaves.get(par[i], 0) + 1
    inner_edges = [(i, par[i]) for i in inner if i != 0]
    total = 0
    for choice in permutations(range(1, m + 1), len(inner) - 1):
        lab = dict(zip(inner, (0,) + choice))
        used = set()
        for a, b in inner_edges:
            d = abs(lab[a] - lab[b])
            if d in used:
                break
            used.add(d)
        else:
            free = [x for x in range(m + 1) if x not in set(lab.values())]
            ps = list(leaves)
            room = [leaves[p] for p in ps]
            cen = [lab[p] for p in ps]

            def deal(k):
                if k == len(free):
                    return 1
                x = free[k]; s = 0
                for j in range(len(ps)):
                    if room[j]:
                        d = abs(x - cen[j])
                        if d not in used:
                            used.add(d); room[j] -= 1
                            s += deal(k + 1)
                            used.discard(d); room[j] += 1
                return s
            total += deal(0)
    for p in leaves:
        total *= factorial(leaves[p])
    return total


def planted_double_star(a, b):
    """T = root - X, X - two centres with a and b leaves (a+b+4 nodes)."""
    return [0, 1, 1] + [2] * a + [3] * b


def planted(parent):
    return [0] + [p + 1 for p in parent]


if __name__ == "__main__":
    import sys
    cases = [(int(x), int(y)) for x, y in (s.split(",") for s in sys.argv[1:])] or [(6, 8)]
    for a, b in cases:
        T = planted_double_star(a, b)
        n = len(T) + 1
        x, y = L(T), L(planted(T))
        f = factorial(a) * factorial(b)
        print(f"a={a} b={b} n={n}  L(T)={x} = {x // f}*a!b!  L(T planted)={y} = {y // f}*a!b!  "
              f"n*L(up)/L(T) = {n * y / x if x else float('inf'):.6f}  {'BELOW' if n * y < x else 'ok'}", flush=True)
