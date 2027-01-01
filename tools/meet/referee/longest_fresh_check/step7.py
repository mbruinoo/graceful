# Step 7: N(E,T) = sum over set partitions of the pieces of prod W_beta, with W_beta a fixed
# combination of N(K,T), K trees. All trees T on 2..8 nodes, forests E with 2 and 3 pieces.
from itertools import combinations, product
from functools import lru_cache
from common import *

P2 = (2, ((0, 1),)); P3 = (3, ((0, 1), (1, 2))); P4 = (4, ((0, 1), (1, 2), (2, 3)))
S3 = (4, ((0, 1), (0, 2), (0, 3)))
FORESTS = {"P2+P2": [P2, P2], "P2+P3": [P2, P3], "P3+P3": [P3, P3], "P2+P4": [P2, P4],
           "P2+S3": [P2, S3], "P3+S3": [P3, S3], "P2+P2+P2": [P2, P2, P2],
           "P2+P2+P3": [P2, P2, P3]}

def set_partitions(items):
    if not items:
        yield []; return
    first, rest = items[0], items[1:]
    for p in set_partitions(rest):
        yield [[first]] + p
        for i in range(len(p)):
            yield p[:i] + [[first] + p[i]] + p[i + 1:]

def connected(verts, edges):
    seen, st = {verts[0]}, [verts[0]]
    while st:
        v = st.pop()
        for a, b in edges:
            for x, y in ((a, b), (b, a)):
                if x == v and y not in seen:
                    seen.add(y); st.append(y)
    return len(seen) == len(verts)

def graphs_connected(beta):
    pairs = list(combinations(beta, 2))
    for m in range(len(pairs) + 1):
        for G in combinations(pairs, m):
            if connected(beta, G):
                yield G

def embeddings(piece, T):
    m, edges = piece
    for g in product(range(len(T)), repeat=m):
        if len(set(g)) == m and all(g[b] in T[g[a]] for a, b in edges):
            yield g

def W_direct(pieces, T):
    beta = list(range(len(pieces)))
    embs = [[(g, frozenset(g)) for g in embeddings(p, T)] for p in pieces]
    meet = {}
    for tup in product(*embs):
        key = frozenset((a, b) for a, b in combinations(beta, 2) if tup[a][1] & tup[b][1])
        meet[key] = meet.get(key, 0) + 1
    s = 0
    for G in graphs_connected(beta):
        s += (-1) ** len(G) * sum(v for k, v in meet.items() if set(G) <= k)
    return s

def glued(pieces):
    """fixed combination: list of (coefficient, K) independent of T"""
    nodes = [(a, x) for a, p in enumerate(pieces) for x in range(p[0])]
    beta = list(range(len(pieces)))
    out, nparts = [], 0
    for rho in set_partitions(nodes):
        if any(len({a for a, _ in cl}) != len(cl) for cl in rho):
            continue
        cls = {x: i for i, cl in enumerate(rho) for x in cl}
        edges = {tuple(sorted((cls[(a, x)], cls[(a, y)]))) for a, p in enumerate(pieces) for x, y in p[1]}
        m = len(rho)
        if len(edges) != m - 1 or not connected(list(range(m)), edges):
            continue
        meets = {(a, b) for a, b in combinations(beta, 2)
                 if any({a, b} <= {c for c, _ in cl} for cl in rho)}
        coef = sum((-1) ** len(G) for G in graphs_connected(beta) if set(G) <= meets)
        if coef:
            out.append((coef, from_edges(m, sorted(edges))))
    return out

def bell(n):
    row = [1]
    for _ in range(n - 1):
        new = [row[-1]]
        for v in row:
            new.append(new[-1] + v)
        row = new
    return row[-1]

def direct_N(pieces, T):
    """disjoint images"""
    embs = [[frozenset(g) for g in embeddings(p, T)] for p in pieces]
    def rec(i, used):
        if i == len(embs):
            return 1
        return sum(rec(i + 1, used | s) for s in embs[i] if not (s & used))
    return rec(0, frozenset())

def main():
    TS = trees(8)
    allT = [T for n in range(2, 9) for T in TS[n]]
    cache = {}
    def combo(ps):
        k = tuple(ps)
        if k not in cache:
            comb = glued(ps)
            r = sum(p[0] for p in ps); b = len(ps); e = sum(len(p[1]) for p in ps)
            lam = bell(r) * 2 ** (b * (b - 1) // 2)
            if b == 1:
                assert all(c == 1 for c, _ in comb)
            assert sum(abs(c) for c, _ in comb) <= lam
            assert all(len(K) - 1 <= e for _, K in comb)
            cache[k] = comb
        return cache[k]
    bad = checks = 0
    for name, E in FORESTS.items():
        multi = 0
        for T in allT:
            total = 0
            for pi in set_partitions(list(range(len(E)))):
                term = 1
                for beta in pi:
                    ps = [E[a] for a in beta]
                    wc = sum(c * count(K, T) for c, K in combo(ps))
                    wd = W_direct(ps, T)
                    checks += 1
                    bad += wc != wd
                    term *= wc
                total += term
            d = direct_N(E, T)
            bad += total != d
            multi += d > 0
        s = combo(E)
        print(f"{name}: trees {len(allT)}, with a disjoint placement {multi}, "
              f"full-block combination: {len(s)} glued trees, sum |coef| {sum(abs(c) for c, _ in s)}")
    print("W checks", checks, "failures", bad)
    assert bad == 0

main()
