"""Checks for BOUND.md section 9: finish the free leaves by Hall (1952) and Erdos-Ginzburg-Ziv,
with no Fourier step.  Builds the labelling and recounts it."""
import random, itertools
from collections import Counter

def hall(z, k, rng):
    """y a permutation of Z_k with y - z_i also one (sum z = 0 mod k), by chains of ejections"""
    assert len(z) == k and sum(z) % k == 0
    for restart in range(200):
        y = [None] * k; yo = [None] * k; lo = [None] * k; order = list(range(k)); rng.shuffle(order)
        ok = True
        for i in order:
            p = i
            for step in range(40 * k * k):
                fit = [l for l in range(k) if lo[l] is None and yo[(l + z[p]) % k] is None]
                if fit:
                    l = rng.choice(fit); v = (l + z[p]) % k; y[p] = v; yo[v] = p; lo[l] = p; break
                l = rng.choice([l for l in range(k) if lo[l] is None]); v = (l + z[p]) % k
                j = yo[v]; lo[(y[j] - z[j]) % k] = None; y[j] = None
                y[p] = v; yo[v] = p; lo[l] = p; p = j
            else:
                ok = False; break
        if ok:
            assert sorted(y) == list(range(k)) and sorted((y[i] - z[i]) % k for i in range(k)) == list(range(k))
            return y
    raise RuntimeError("hall: not found")

def zero_block(items, k):
    """k of the (node, z) items with z-sum 0 mod k (items: at least 2k-1)"""
    it = items[:2 * k - 1]
    reach = [dict() for _ in range(k + 1)]; reach[0][0] = ()
    for i, (_, z) in enumerate(it):
        for c in range(k - 1, -1, -1):
            for s, sub in list(reach[c].items()):
                reach[c + 1].setdefault((s + z) % k, sub + (i,))
    pick = set(reach[k][0])
    return [it[i] for i in pick], [x for i, x in enumerate(items) if i not in pick]

def finish(n, parent, k, rng, draws=200):
    """tree given by parents (node 0 the root). Returns (labelling ok, draws used) or (False, why)"""
    deg = [0] * n; col = [0] * n
    for v in range(1, n):
        deg[v] += 1; deg[parent[v]] += 1; col[v] = 1 - col[parent[v]]
    leaves = [v for v in range(1, n) if deg[v] == 1]
    c = max((0, 1), key=lambda c: sum(col[v] == c for v in leaves))
    I = [v for v in leaves if col[v] == c]; Is = set(I); top = c
    q = len(I)
    tn = [0] * k; tl = [0] * k
    for i in range(n): tn[i % k] += 1
    for i in range(1, n): tl[i % k] += 1
    R = [v for v in range(n) if v not in Is]
    E = [v for v in range(1, n) if v not in Is]          # edges inside R
    why = Counter()
    for draw in range(1, draws + 1):
        x = [None] * n
        for v in R: x[v] = rng.randrange(k)
        length = lambda v: ((x[v] - x[parent[v]]) if col[v] == top else (x[parent[v]] - x[v])) % k
        N = tn[:]; M = tl[:]
        for v in R: N[x[v]] -= 1
        for v in E: M[length(v)] -= 1
        s = min(N + M)
        if s < 0: why["a count already too big"] += 1; continue
        z = {u: x[parent[u]] for u in I}
        if (sum(z.values()) + sum(l * M[l] for l in range(k)) - sum(y * N[y] for y in range(k))) % k:
            why["sum condition"] += 1; continue
        A = [y for y in range(k) for _ in range(N[y] - s)]
        B = [l for l in range(k) for _ in range(M[l] - s)]
        by = {}
        for u in I: by.setdefault(z[u], []).append(u)
        for t in range(20):
            rng.shuffle(B)
            need = Counter((y - l) % k for y, l in zip(A, B))
            if all(len(by.get(w, [])) >= m for w, m in need.items()): break
        else:
            why["pattern short"] += 1; continue
        for y, l in zip(A, B):
            u = by[(y - l) % k].pop(); x[u] = y
        rest = [(u, z[u]) for w in by for u in by[w]]
        assert len(rest) == k * s and sum(w for _, w in rest) % k == 0
        rng.shuffle(rest)
        while rest:
            if len(rest) >= 2 * k: block, rest = zero_block(rest, k)
            else: block, rest = rest, []
            for (u, _), y in zip(block, hall([w for _, w in block], k, rng)): x[u] = y
        # recount from the whole tree
        cn = Counter(x); cl = Counter(length(v) for v in range(1, n))
        assert all(cn[r] == tn[r] and cl[r] == tl[r] for r in range(k))
        return True, draw
    return False, why.most_common()

def tree(n, per, rng):
    """random tree: a random core, then leaves, at most `per` on a core node"""
    core = max(2, n // 2)
    parent = [0] + [rng.randrange(v) for v in range(1, core)]
    slots = [v for v in range(core) for _ in range(per)]; rng.shuffle(slots)
    return parent + slots[:n - core]

def pairs_solvable(k, pats):
    """y distinct over the group, lengths y-a, y-b each remainder twice (the statement that FAILS)"""
    return any(all(v == 2 for v in Counter((y - w) % k for y, p in zip(perm, pats) for w in p).values())
               for perm in itertools.permutations(range(k)))

if __name__ == "__main__":
    rng = random.Random(3)
    for k in range(1, 8):
        for z in itertools.combinations_with_replacement(range(k), k):
            if sum(z) % k == 0: hall(list(z), k, rng)
    for k in (11, 31, 101):
        for t in range(100):
            z = [rng.randrange(k) for _ in range(k - 1)]; z.append(-sum(z) % k)
            if t % 3 == 0: z = [1] * (k - 2) + [2, 0]   # nearly all equal
            hall(z, k, rng)
    print("Hall: every zero-sum multiset for k <= 7, and 300 more at k = 11, 31, 101")
    for k in (3, 5, 11, 31):
        for per in (1, 4):
            out = []
            for mult in (4, 8, 16, 32, 64, 128):
                n = mult * k * 4
                if n > 8000: continue
                got = sum(finish(n, tree(n, per, rng), k, rng)[0] is True for _ in range(10))
                out.append(f"n={n}: {got}/10")
                if got == 10: break
            print(f"k={k} at most {per} leaves a node:", "; ".join(out), flush=True)
    print(f"control, two neighbours: k=3 patterns (0,0),(0,0),(1,2) solvable? {pairs_solvable(3, [(0,0),(0,0),(1,2)])}")
    assert not pairs_solvable(3, [(0, 0), (0, 0), (1, 2)])
    print("ALL PASSED (every success recounted)")
