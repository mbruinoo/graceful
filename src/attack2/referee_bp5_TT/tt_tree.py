# Referee TT: build S(J,3,M) from a block table using only the README definitions
# (Theorem 20.8 Families 3/4 typed from the README tables, bp3 Lemmas A and B, frame of bp4 Lemma F
# or bp5 Lemma F2, Lemma 22.22, Lemma 22.1), then check the labelling against the tree definition.
# No bp3/bp4/bp5/referee code is imported.
import sys, json

def top(J):
    """Theorem 20.7 data from Theorem 20.8: H, slot map e, first leaves {hub: [cells]}."""
    e, fl = {}, {}
    if J % 4 == 3:                      # Family 3
        s = (J - 3) // 4; k = 2 * s + 1
        for h in range(k + 1, 2 * k + 2): e[h] = 4 * k + 3 - h
        for h in range(2 * k + 2, 3 * k + 2): e[h] = 6 * k + 4 - h
        for j in range(1, s + 2): fl[k + j] = [2 * s + 1 - j]                 # A
        fl[k + s + 2] = [3 * k + s + 3]                                         # B
        for j in range(1, s): fl[k + s + 2 + j] = [s - j]                       # C
        fl[2 * k + 1] = []
        fl[2 * k + 2] = [k, 4 * k + 2]                                          # D
        for j in range(1, s): fl[2 * k + 2 + j] = [4 * k + 2 - j]               # E
        fl[2 * k + s + 2] = [3 * k + s + 2]                                     # F
        for j in range(1, s + 1): fl[2 * k + s + 2 + j] = [3 * k + s + 2 - j]   # G
    elif J % 4 == 2:                    # Family 4
        r = (J - 2) // 4; k = 2 * r + 1
        e[k - 1] = 2 * k + 2
        for j in range(1, r): e[k + j] = 3 * k + 2 - j
        for j in range(1, r + 1): e[k + r - 1 + j] = 2 * k + r + 3 - j
        e[2 * k] = 2 * k + 1
        for j in range(1, r): e[2 * k + j] = 4 * k + 1 - j
        e[2 * k + r] = 2 * k + r + 3
        for j in range(1, r + 2): e[2 * k + r + j] = 4 * k + 2 - r - j
        fl[k - 1] = [k - 2]
        for j in range(1, r): fl[k + j] = [k - 2 - j]
        fl[k + r] = [3 * k + r]
        for j in range(1, r): fl[k + r + j] = [r - j]
        fl[2 * k] = []
        fl[2 * k + 1] = [2 * k - 1, 4 * k - 1]
        for j in range(1, r): fl[2 * k + 1 + j] = [4 * k - 1 - j]
        for j in range(1, r): fl[2 * k + r + j] = [3 * k + r - j]
        fl[3 * k - 1] = [k]
        fl[3 * k] = [4 * k]
    else:
        raise ValueError
    H = sorted(e)
    # Theorem 20.7 hypotheses
    assert len(H) == J and J in e and J + 1 in e and set(H) <= set(range(1, 2 * J + 1))
    assert e[J] == J + 1 and e[J + 1] == 2 * J
    assert sorted(e.values()) == list(range(J + 1, 2 * J + 1))
    assert sorted(e[h] - h for h in H) == list(range(1, J + 1))
    assert sorted(fl) == H and fl[J] == [] and len(fl[J + 1]) == 2
    assert all(len(fl[h]) == 1 for h in H if h not in (J, J + 1))
    leaves = sorted(x for h in H for x in fl[h])
    assert leaves == sorted(set(range(1, 2 * J + 1)) - set(H))
    assert sorted(abs(x - h) for h in H for x in fl[h]) == list(range(1, J + 1))
    return H, e, fl

def lemmaB(J):
    """b -> (s, w) for B0 (bp3 Lemma B)."""
    mp = {}
    if J % 2 == 1:
        k = (J - 1) // 2
        mp[1] = (1, 0); mp[3] = (2, 1); mp[6] = (4, 2)
        for m in range(1, k): mp[4 * m + 3] = (2 * m + 1, 2 * m + 2)
        for m in range(2, k + 1): mp[4 * m + 1] = (2 * m + 2, 2 * m - 1)
    else:
        k = J // 2
        mp[1] = (1, 0); mp[3] = (2, 1); mp[6] = (3, 3)
        for m in range(1, k): mp[4 * m + 3] = (2 * m + 3, 2 * m)
        for m in range(2, k): mp[4 * m + 1] = (2 * m, 2 * m + 1)
    B0 = sorted({1, 3, 6} | set(range(7, 2 * J, 2)))
    assert sorted(mp) == B0
    assert all(s + w == b for b, (s, w) in mp.items())
    assert sorted(s for s, w in mp.values()) == list(range(1, J)) + [J + 1]
    assert sorted(w for s, w in mp.values()) == list(range(0, J))
    return mp

def bottom(J, fam, K0, D, i):
    """Pairs with shifts: list of (cells, shift).  Frame + dominoes from blocks."""
    k = J // 2
    parts = [([3, 4, 5], 0)]
    if J % 4 == 3:
        assert J == 4 * (K0 + D * i) + 3
        parts += [([3 * k + 4], 1), ([6, 8], -6), ([7, k + 7], k - 5), ([k + 6, 3 * k + 5], -(k - 4))]
    else:
        assert J == 4 * (K0 + D * i) + 2
        parts += [([4 * k - 5], 1), ([6, 8], -6), ([7, k + 5], k - 3), ([k + 4, 4 * k - 4], -(k - 2))]
    for part, s, v, n, a, b, c in fam:
        s, v, n = s + a * i, v + b * i, n + c * i
        assert n >= 1
        for j in range(n):
            u, w = s + j, v + n - 1 - j
            t = 2 * (w - u) if part == "e" else 2 * (w - u) - 1
            parts.append(([2 * u + 1, 2 * u + 2], t))
    return parts

def build(J, M, parts):
    H, e, fl = top(J)
    # (I): shifts, cells, images
    cells = sorted(x for c, t in parts for x in c)
    assert cells == list(range(1, 2 * J + 1)), "cells not a partition of [1,2J]"
    T = sorted(h - J for h in H)
    assert sorted(t for c, t in parts) == T, "shifts are not T, each once"
    img = sorted(x + t for c, t in parts for x in c)
    assert img == [0] + list(range(2, 2 * J + 1)), "images not {0} u [2,2J]"
    # (II) and BP_J
    mpB = lemmaB(J)
    hub = {}
    for c, t in parts:
        h = J + t; c = sorted(c)
        hub[h] = dict(b=c[0], L=c[1:])
    assert sorted(hub[h]["b"] for h in H) == sorted(mpB), "B != B0"
    for h in H: hub[h]["w"] = mpB[hub[h]["b"]][1]
    assert len(hub[J]["L"]) == 2 and len(hub[J + 1]["L"]) == 0
    assert all(len(hub[h]["L"]) == 1 for h in H if h not in (J, J + 1))
    sums = sorted([hub[h]["b"] - hub[h]["w"] for h in H] + [hub[h]["b"] + h for h in H]
                  + [l + h for h in H for l in hub[h]["L"]])
    assert sums == list(range(1, 3 * J + 1)), "BP_J sums"
    # core (Lemma 22.22) and tree (Lemma 22.1), q = 2
    m = J * (3 + M); R = M - 2
    lab_top = lambda u: m - u
    edges = []
    for h in H:
        c1 = J - 1 - hub[h]["w"]; c2 = hub[h]["b"]; c3 = h + J - 1
        delta = J + e[h] - h
        w1, w2, w3 = lab_top(c1), c2, lab_top(c3)
        edges += [(0, w1), (w1, w2), (w2, w3)]
        for f in fl[h]: edges.append((w3, lab_top(f + J - 1)))
        for l in hub[h]["L"]: edges.append((w3, l))
        for t in range(R): edges.append((w3, lab_top(c3 + delta + J * t)))
    return m, edges

def check_tree(J, M, m, edges):
    """Graceful labelling of S(J,3,M), centre 0, growth order (lengths decrease away from 0)."""
    verts = {x for ed in edges for x in ed}
    assert len(edges) == m and verts == set(range(m + 1)), "labels not 0..m"
    assert sorted(abs(a - b) for a, b in edges) == list(range(1, m + 1)), "lengths not 1..m"
    adj = {x: [] for x in verts}
    for a, b in edges: adj[a].append(b); adj[b].append(a)
    # tree + shape via BFS from 0
    par = {0: None}; depth = {0: 0}; order = [0]
    for x in order:
        for y in adj[x]:
            if y == par[x]: continue
            assert y not in par, "cycle"
            par[y] = x; depth[y] = depth[x] + 1; order.append(y)
    assert len(order) == m + 1, "not connected"
    assert len(adj[0]) == J
    for x in order:
        d = depth[x]; ch = len(adj[x]) - (0 if x == 0 else 1)
        if d in (1, 2): assert ch == 1
        elif d == 3: assert ch == M
        elif d == 4: assert ch == 0
        elif d > 4: raise AssertionError("too deep")
    # growth: length strictly decreases from parent edge to child edge
    for x in order:
        if x == 0 or par[x] == 0: continue
        assert abs(x - par[x]) < abs(par[x] - par[par[x]]), "growth order"
    return True

def run(path, Js_or_is, Ms):
    F = json.load(open(path)); fam = [tuple(b) for b in F["blocks"]]
    K0, D = F["K0"], F["D"]; kind = F.get("kind", "J3")
    res = []
    for i in Js_or_is:
        K = K0 + D * i; J = 4 * K + (3 if kind == "J3" else 2)
        parts = bottom(J, fam, K0, D, i)
        for M in Ms:
            m, edges = build(J, M, parts)
            res.append((J, M, check_tree(J, M, m, edges)))
    return res

if __name__ == "__main__":
    path = sys.argv[1]
    iv = [int(x) for x in sys.argv[2].split(",")]
    Ms = [int(x) for x in sys.argv[3].split(",")]
    for J, M, ok in run(path, iv, Ms):
        print(path.split("/")[-1], "J =", J, "M =", M, ok)
