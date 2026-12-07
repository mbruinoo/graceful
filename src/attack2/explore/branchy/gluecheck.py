#!/usr/bin/env python3
"""Lemma G check: a graceful tree T with m edges and 0 at v, plus a branchy block at offset m hung at v,
is graceful.  Random trees on 2..8 vertices, a graceful labelling found by search, then Theorem S blocks
(stars, c = 1..4) attached at the vertex labelled 0; the glued tree is checked as a graceful labelling from
the definition (vertex labels distinct in 0..M, edge lengths exactly 1..M).
Usage: gluecheck.py TRIALS SEED"""
import sys, random, itertools
sys.dont_write_bytecode = True
from construct import star_block


def random_tree(n, rng):
    if n == 1:
        return []
    if n == 2:
        return [(0, 1)]
    pr = [rng.randrange(n) for _ in range(n - 2)]
    deg = [1] * n
    for x in pr:
        deg[x] += 1
    edges = []
    for x in pr:
        leaf = min(i for i in range(n) if deg[i] == 1)
        edges.append((leaf, x)); deg[leaf] -= 1; deg[x] -= 1
    u, w = [i for i in range(n) if deg[i] == 1]
    edges.append((u, w))
    return edges


def graceful(n, edges, rng):
    perms = list(itertools.permutations(range(n)))
    rng.shuffle(perms)
    for f in perms:
        if len({abs(f[a] - f[b]) for a, b in edges}) == n - 1:
            return f
    return None


def is_graceful(nv, edges, lab):
    M = len(edges)
    return nv == M + 1 and sorted(lab) == list(range(M + 1)) and \
        sorted(abs(lab[a] - lab[b]) for a, b in edges) == list(range(1, M + 1))


if __name__ == "__main__":
    T, seed = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(seed)
    ok = tot = nonstar = 0
    for _ in range(T):
        n = rng.randint(2, 8)
        edges = random_tree(n, rng)
        f = graceful(n, edges, rng)
        m = n - 1
        v = f.index(0)
        if any(v not in e for e in edges):
            nonstar += 1
        for c in range(1, 5):
            for k in range(1, 2 * m + 2):
                if k % 2 == 0 and k > 2 * m:
                    continue
                arms, a = star_block(m, c, k)
                lab = list(f)
                E = list(edges)
                for par, labs in arms:
                    ids = []
                    for u, p in enumerate(par):
                        ids.append(len(lab)); lab.append(labs[u])
                        E.append((v if p < 0 else ids[p], ids[u]))
                tot += 1
                ok += is_graceful(len(lab), E, lab)
    print(f"glued trees checked: {tot}, graceful: {ok}  (base trees: {T}, of which {nonstar} not a star centred at the vertex labelled 0)")
