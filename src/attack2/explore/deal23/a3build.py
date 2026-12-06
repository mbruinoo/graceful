# Stems of length A (here A = 3): Lemma 22.17 deal from a stored core, built from coordinates,
# checked against the tree definition (own checker, generic A).
import random, sys
from collections import Counter
from a3 import shifts
from a3cov import allcores
from reach import reach, multisets
from jump import is_jump
from pieces import jumps, window, punct, concat

def build(C, d, rho):
    J, A, q = C["J"], C["A"], C["q"]; D = sum(d); ht = A % 2 == 1
    s = sum(1 for path, lv, dd in C["core"] for same, c in lv if same)
    T = (A // 2 + (1 if ht else 0)) * J + (s if ht else sum(1 for path, lv, dd in C["core"] for same, c in lv if not same))
    m = J * A + J * q + D
    beta = T - 1 if ht else None
    assert ht
    lab = lambda c, top: m - c if top else c
    sh = shifts(C); owner = {}
    for i, t in enumerate(sh): owner.setdefault(t, i)
    deal = [[] for _ in range(J)]
    for x in range(1, D + 1):
        i = owner[rho[x-1] - x]; deal[i].append(beta + rho[x-1])
    assert [len(v) for v in deal] == list(d)
    edges = []; hubs = []; leaves = []
    for i, (path, lv, dd) in enumerate(C["core"]):
        prev = 0
        for k, c in enumerate(path, 1):
            v = lab(c, k % 2 == 1); edges.append((prev, v)); prev = v
        hubs.append(prev); L = []
        for same, c in lv: L.append(lab(c, ht if same else not ht))
        for c in deal[i]: L.append(lab(c, True))
        edges += [(prev, v) for v in L]; leaves.append(L)
    return m, edges, hubs, leaves

def check_A(J, A, m, edges, hubs, leaves, sizes):
    labs = sorted({v for e in edges for v in e})
    if len(edges) != m or labs != list(range(m + 1)): return "labels"
    if sorted(abs(a - b) for a, b in edges) != list(range(1, m + 1)): return "lengths"
    adj = {}
    for a, b in edges: adj.setdefault(a, []).append(b); adj.setdefault(b, []).append(a)
    if len(adj[0]) != J: return "centre"
    hs = set(hubs)
    for w in adj[0]:                      # walk each stem
        prev, cur = 0, w
        for step in range(1, A):
            nx = [x for x in adj[cur] if x != prev]
            if len(nx) != 1: return "stem"
            prev, cur = cur, nx[0]
        if cur not in hs: return "hub"
        lv = [x for x in adj[cur] if x != prev]
        if any(len(adj[x]) != 1 for x in lv): return "leaf"
    if sorted(len(adj[h]) - 1 for h in hubs) != sorted(sizes): return "sizes"
    es = sorted(edges, key=lambda e: -abs(e[0] - e[1])); seen = set(es[0])
    if 0 not in seen: return "growth start"
    for a, b in es[1:]:
        if (a in seen) == (b in seen): return "growth"
        seen.add(a); seen.add(b)
    return None

if __name__ == "__main__":
    tot = bad = 0
    for J, H in [(4, 6), (5, 5), (6, 4), (7, 4), (8, 3), (9, 3), (10, 3), (11, 3)]:
        cs = allcores(J); n = 0
        for sz in multisets(J, 1, H):
            for C in cs:
                S = shifts(C); a = reach(S, C["q"], sz)
                if a:
                    d = [M - C["q"] for M in a]
                    X = [t for t, k in zip(S, d) for _ in range(k)]
                    ok, rho = is_jump(X, True)
                    res = check_A(J, 3, *build(C, d, rho), sz); tot += 1; n += 1
                    if res: bad += 1; print("FAIL", J, sz, res)
                    break
        print("A=3 J", J, "sizes 1..", H, "built+checked", n, flush=True)
    # Theorem 21.5 analogue (A = 3, J = 4, 5, 6, q = 2 cores), random sizes up to 60
    rnd = random.Random(3); n = 0
    for C in allcores(4) + allcores(5) + allcores(6):
        if C["q"] != 2: continue
        J = C["J"]; S = shifts(C)
        for _ in range(60):
            if J % 2:      # exactly one odd multiplicity, nested: one value on the middle, pairs on +-a
                vals = sorted(rnd.sample(range(2, 60), (J + 1) // 2), reverse=True)
                asg = {0: vals[0]}
                for a, v in enumerate(vals[1:], 1): asg[a] = asg[-a] = v
                inner = list(range(1, J, 2)); vs = vals
            else:
                vals = sorted(rnd.sample(range(2, 60), J // 2), reverse=True)
                asg = {}
                for a, v in enumerate(vals, 1): asg[a] = asg[-a] = v
                inner = list(range(2, J, 2)); vs = vals
            D = [vs[j] - vs[j+1] for j in range(len(vs) - 1)]
            rho = []
            for N, dl in zip(inner, D):
                pc = punct(N // 2) if N % 2 == 0 else window((N - 1) // 2)
                for _ in range(dl): rho = concat(rho, pc)
            rho = concat(rho, *[punct(J // 2) if J % 2 == 0 else window(J // 2)] * (vs[-1] - 2))
            d = [Counter(jumps(rho))[t] for t in S]
            sz = [asg[t] for t in S]
            res = check_A(J, 3, *build(C, d, rho), sz); tot += 1; n += 1
            if res: bad += 1; print("FAIL 21.5-analogue", J, sz, res)
    print("A=3 Theorem 21.5 analogue random:", n)
    print("A=3 total checked", tot, "failures", bad)
