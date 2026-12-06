# check5.py: bp5 independent end-to-end check, adapted from referee_bp4_PP/core_pp.py (no bp3/bp4
# code imported); the block table is read from a family json (K0, D, blocks).
# For J = 4K+3 with K = K0 + D*i it builds, from the README definitions only,
#   1. the BP_J bottom: frame of Lemma F + dominoes from the hand-transcribed block table;
#   2. w from Lemma B's formula (bp3), written out again here;
#   3. the hooked top of Theorem 20.7 with Family 3 of Theorem 20.8 (hubs, slots, first leaves
#      recoded from the README table) and checks the Theorem 20.7 hypotheses;
#   4. the core of Lemma 22.22 and checks Lemma 22.1's hypotheses (T),(B),(S),(K),(P),(O) literally;
#   5. the labelling of Lemma 22.1 for each M and checks it against the tree definition:
#      spider S(J,3,M), labels 0..m, lengths 1..m, centre 0, growth order (longest first, each edge
#      adds exactly one new vertex to the part built, starting from the vertex labelled 0).
# Usage: python3 check5.py family.json J1,J2,... Mmax
import sys
import json
FAM = None   # set from argv: (K0, D, blocks)
FAMKIND = None; JCUR = [None]


def blocks_at_K(K):
    K0, D, B = FAM
    assert K >= K0 and (K - K0) % D == 0 and FAMKIND == ("J3" if 4 * K + 3 == JCUR[0] else "J2")
    i = (K - K0) // D
    return [(p, s + i * a, v + i * b, n + i * c) for p, s, v, n, a, b, c in B]


def family3_top(J):
    """Theorem 20.8 Family 3: returns H, e (dict), leaves (dict hub -> list of top first leaves)."""
    k = (J - 1) // 2; s = (k - 1) // 2
    assert J == 4 * s + 3 and s >= 1
    H = list(range(k + 1, 3 * k + 2))
    e = {h: (4 * k + 3 - h if h <= 2 * k + 1 else 6 * k + 4 - h) for h in H}
    lv = {h: [] for h in H}
    for j in range(1, s + 2): lv[k + j].append(k - j)                    # A
    lv[k + s + 2].append(3 * k + s + 3)                                  # B
    for j in range(1, s): lv[k + s + 2 + j].append(s - j)                # C
    lv[2 * k + 2] += [k, 4 * k + 2]                                       # D
    for j in range(1, s): lv[2 * k + 2 + j].append(4 * k + 2 - j)        # E
    lv[2 * k + s + 2].append(3 * k + s + 2)                              # F
    for j in range(1, s + 1): lv[2 * k + s + 2 + j].append(3 * k + s + 2 - j)  # G
    return H, e, lv


def family4_top(J):
    """Theorem 20.8 Family 4 (J = 4r+2, k = 2r+1), transcribed from the README tables."""
    k = J // 2; r = (k - 1) // 2
    assert J == 4 * r + 2 and r >= 1
    H = [k - 1] + list(range(k + 1, 2 * k - 1)) + list(range(2 * k, 3 * k + 1))
    e = {k - 1: 2 * k + 2, 2 * k: 2 * k + 1, 2 * k + r: 3 * k + 2 - r}
    for h in range(k + 1, k + r): e[h] = 4 * k + 2 - h
    for h in range(k + r, 2 * k - 1): e[h] = 4 * k + 1 - h
    for h in range(2 * k + 1, 2 * k + r): e[h] = 6 * k + 1 - h
    for h in range(2 * k + r + 1, 3 * k + 1): e[h] = 6 * k + 2 - h
    lv = {h: [] for h in H}
    lv[k - 1].append(k - 2)
    for h in range(k + 1, k + r): lv[h].append(2 * k - 2 - h)
    lv[k + r].append(3 * k + r)
    for h in range(k + r + 1, 2 * k - 1): lv[h].append(2 * k - 1 - h)
    lv[2 * k + 1] += [2 * k - 1, 4 * k - 1]
    for h in range(2 * k + 2, 2 * k + r + 1): lv[h].append(6 * k - h)
    for h in range(2 * k + r + 1, 3 * k - 1): lv[h].append(6 * k - 1 - h)
    lv[3 * k - 1].append(k); lv[3 * k].append(4 * k)
    return H, e, lv


def check_top(J, H, e, lv):
    assert len(H) == J and set(H) <= set(range(1, 2 * J + 1)) and J in H and J + 1 in H
    assert sorted(e.values()) == list(range(J + 1, 2 * J + 1))
    assert sorted(e[h] - h for h in H) == list(range(1, J + 1))
    assert e[J] == J + 1 and e[J + 1] == 2 * J
    assert len(lv[J]) == 0 and len(lv[J + 1]) == 2 and all(len(lv[h]) == 1 for h in H if h not in (J, J + 1))
    allv = sorted(x for h in H for x in lv[h])
    assert allv == sorted(set(range(1, 2 * J + 1)) - set(H))
    assert sorted(abs(x - h) for h in H for x in lv[h]) == list(range(1, J + 1))


def bottom(J):
    """BP_J bottom parts: dict shift t -> list of cells (min first)."""
    if J % 4 == 3:          # bp4 Lemma F frame
        k = (J - 1) // 2; K = (k - 1) // 2
        assert J == 4 * K + 3
        parts = {0: [3, 4, 5], 1: [3 * k + 4], -6: [6, 8], k - 5: [7, k + 7], -(k - 4): [k + 6, 3 * k + 5]}
    else:                   # bp5 frame E, J = 2k, k odd
        k = J // 2; K = (k - 1) // 2
        assert J == 4 * K + 2
        parts = {0: [3, 4, 5], 1: [4 * k - 5], -6: [6, 8], k - 3: [7, k + 5], -(k - 2): [k + 4, 4 * k - 4]}
    for p, s, v, n in blocks_at_K(K):
        assert n >= 1
        for j in range(n):
            u = s + j; vv = v + n - 1 - j
            y = 2 * vv if p == "o" else 2 * vv + 1
            t = y - (2 * u + 1)
            assert t not in parts, ("shift reused", t)
            parts[t] = [2 * u + 1, 2 * u + 2]
    return parts


def lemmaB_w(J, b):
    """bp3 Lemma B: b -> (s, w)."""
    if J % 2 == 0:          # J = 2k
        k = J // 2
        if b == 1: return 1, 0
        if b == 3: return 2, 1
        if b == 6: return 3, 3
        if b % 4 == 3: m = (b - 3) // 4; assert 1 <= m <= k - 1; return 2 * m + 3, 2 * m
        if b % 4 == 1: m = (b - 1) // 4; assert 2 <= m <= k - 1; return 2 * m, 2 * m + 1
        raise AssertionError(b)
    k = (J - 1) // 2
    if b == 1: return 1, 0
    if b == 3: return 2, 1
    if b == 6: return 4, 2
    if b % 4 == 3: m = (b - 3) // 4; assert 1 <= m <= k - 1; return 2 * m + 1, 2 * m + 2
    if b % 4 == 1: m = (b - 1) // 4; assert 2 <= m <= k; return 2 * m + 2, 2 * m - 1
    raise AssertionError(b)


def build(J):
    H, e, lv = (family3_top(J) if J % 4 == 3 else family4_top(J)); check_top(J, H, e, lv)
    parts = bottom(J)
    T = sorted(h - J for h in H)
    assert sorted(parts) == T                                   # each shift exactly once
    cells = sorted(x for P in parts.values() for x in P)
    assert cells == list(range(1, 2 * J + 1))
    # hub h' = J + t gets bottom part; check part sizes 2 - t(h')
    rows = {}
    ws = []; ss = []
    for t, P in parts.items():
        h = J + t; assert h in H
        assert len(P) == 3 - len(lv[h])            # b plus 2 - t(h') leaves
        b = min(P); L = [x for x in P if x != b]
        sv, w = lemmaB_w(J, b); assert sv + w == b
        ss.append(sv); ws.append(w)
        rows[h] = (b, L, w)
    assert sorted(ws) == list(range(J)) and sorted(ss) == list(range(1, J)) + [J + 1]
    # BP_J condition from README, literally
    vals = sorted([rows[h][0] - rows[h][2] for h in H] + [rows[h][0] + h for h in H] +
                  [l + h for h in H for l in rows[h][1]])
    assert vals == list(range(1, 3 * J + 1)), "BP_J sums"
    # Lemma 22.22 -> core data: stem (c1 top, c2 bottom, c3 top), leaves, delta
    core = []
    for h in H:
        b, L, w = rows[h]
        c1 = J - 1 - w; c3 = h + J - 1
        leaves = [("top", f + J - 1) for f in lv[h]] + [("bot", l) for l in L]
        core.append((c1, b, c3, leaves, J + e[h] - h))
    return core


def check_hyp(J, core):
    """Lemma 22.1 hypotheses (A = 3, hub on top, q = 2)."""
    top = []; bot = []; same = []; co = []; delt = []; hubs = []
    for c1, c2, c3, leaves, d in core:
        top += [c1, c3]; bot += [c2]; co += [0 + c1, c1 + c2, c2 + c3]; delt.append(d); hubs.append(c3)
        for side, c in leaves:
            if side == "top": top.append(c); same.append(abs(c3 - c))
            else: bot.append(c); co.append(c3 + c); assert c > c2, "(O) leaf"
        assert c3 > c1, "(O) path"
    s = len(same); Tn = len(top); B = J * 5 - Tn; Kc = J * 5 - s
    assert sorted(top) == list(range(Tn)), "(T)"
    assert sorted(bot) == list(range(1, B + 1)), "(B)"
    assert sorted(same) == list(range(1, s + 1)), "(S)"
    assert sorted(co) == list(range(Kc)), "(K)"
    assert sorted(delt) == list(range(s + 1, s + J + 1)), "(P) offsets"
    assert sorted(c3 + d for c1, c2, c3, l, d in core) == list(range(Tn, Tn + J)), "(P) hub side"
    return Tn, B, s


def tree_check(J, core, M):
    m = J * (3 + M); R = M - 2
    lab = lambda side, c: m - c if side == "top" else c
    E = []; deg = {}
    for c1, c2, c3, leaves, d in core:
        w1, w2, hb = lab("top", c1), lab("bot", c2), lab("top", c3)
        lvs = [lab(sd, c) for sd, c in leaves] + [lab("top", c3 + d + J * t) for t in range(R)]
        E += [(0, w1), (w1, w2), (w2, hb)] + [(hb, x) for x in lvs]
    assert len(E) == m
    V = sorted({x for ed in E for x in ed})
    assert V == list(range(m + 1)), "labels"          # m+1 distinct labels, m edges
    for a, b in E: deg[a] = deg.get(a, 0) + 1; deg[b] = deg.get(b, 0) + 1
    # shape: m edges on m+1 vertices + connected (checked by growth below) = tree;
    # centre 0 has degree J, J hubs of degree M+1, 2J path vertices of degree 2, rest leaves
    from collections import Counter
    cnt = Counter(deg.values())
    assert deg[0] == J
    exp = Counter({2: 2 * J, M + 1: J, 1: J * M}); exp[J] += 1
    assert cnt == exp, (cnt, exp)
    assert sorted(abs(a - b) for a, b in E) == list(range(1, m + 1)), "lengths"
    built = {0}
    for a, b in sorted(E, key=lambda ed: -abs(ed[0] - ed[1])):
        if (a in built) == (b in built): return False
        built.add(b if a in built else a)
    return len(built) == m + 1


if __name__ == "__main__":
    F = json.load(open(sys.argv[1])); FAM = (F["K0"], F["D"], [tuple(b) for b in F["blocks"]]); FAMKIND = F.get("kind", "J3")
    Js = [int(x) for x in sys.argv[2].split(",")]; Mmax = int(sys.argv[3])
    for J in Js:
        JCUR[0] = J
        core = build(J); Tn, B, s = check_hyp(J, core)
        ok = all(tree_check(J, core, M) for M in range(2, Mmax + 1))
        print(f"J={J} K={J//4} BP_J ok, hyp ok (T={Tn},B={B},s={s}), trees M=2..{Mmax}: {ok}", flush=True)
