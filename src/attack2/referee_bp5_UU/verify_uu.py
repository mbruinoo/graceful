#!/usr/bin/env python3
"""Referee UU: end-to-end builder/verifier for S(J,3,M) centre-0 growth placements (bp5 claim).
Own code: reads only the json block tables (K0, D, blocks, kind). Pipeline from README definitions:
 top (Thm 20.8 Fam 3/4) + frame + blocks -> bottom parts -> Lemma B w -> Lemma 22.22 core -> Lemma 22.1 labels
 -> verify the TREE DEFINITION directly (shape S(J,3,M), labels, lengths, centre 0, growth order).
usage: verify_uu.py Jlist|range  Mmin Mmax
"""
import json, sys, os
from collections import Counter

D = os.path.dirname(os.path.abspath(__file__))
BP5 = os.path.join(D, "..", "explore", "bp5")
def load(n): return json.load(open(os.path.join(BP5, n)))

FAMS = {("J3", 1): "famA_J3_Kodd.json", ("J3", 0): "famB_J3_Keven.json",
        ("J2", 1): "famC_J2_Kodd.json", ("J2", 0): "famD_J2_Keven.json"}
FAMS_CACHE = {}
SINGLE = {}
for K in range(4, 9): SINGLE[("J3", K)] = f"single_K{K}.json"
for K in range(3, 9): SINGLE[("J2", K)] = f"single_J2_K{K}.json"


def pick(J):
    """return (kind, K, blocklist at this K, source name) or None if J outside claimed range."""
    if J % 4 == 3 and J >= 19: kind, K = "J3", (J - 3) // 4
    elif J % 4 == 2 and J >= 14: kind, K = "J2", (J - 2) // 4
    else: return None
    if (kind, K) in SINGLE:
        F = load(SINGLE[(kind, K)]); assert F["K0"] == K
        return kind, K, [tuple(b[:4]) for b in F["blocks"]], SINGLE[(kind, K)]
    name = FAMS[(kind, K % 2)]
    if name not in FAMS_CACHE: FAMS_CACHE[name] = load(name)
    F = FAMS_CACHE[name]
    assert F["D"] == 2 and F.get("kind", "J3") == kind
    if K < F["K0"] or (K - F["K0"]) % 2: return None
    i = (K - F["K0"]) // 2
    return kind, K, [(p, s + i * a, v + i * b, n + i * c) for p, s, v, n, a, b, c in F["blocks"]], name


# ---------- top: Theorem 20.8 families 3 and 4, written from the README tables -------------------
def top3(J):
    k = (J - 1) // 2; s = (k - 1) // 2; assert J == 4 * s + 3 == 2 * k + 1
    H = list(range(k + 1, 3 * k + 2))
    e = {}
    for h in H: e[h] = 4 * k + 3 - h if h <= 2 * k + 1 else 6 * k + 4 - h
    lf = {h: [] for h in H}
    for h in range(k + 1, k + s + 2): lf[h].append(2 * k - h)                 # A: leaf k-j, hub k+j
    lf[k + s + 2].append(3 * k + s + 3)                                       # B
    for h in range(k + s + 3, 2 * k + 1): lf[h].append(s - (h - (k + s + 2)))  # C
    lf[2 * k + 2] += [k, 4 * k + 2]                                           # D
    for h in range(2 * k + 3, 2 * k + s + 2): lf[h].append(4 * k + 2 - (h - (2 * k + 2)))  # E
    lf[2 * k + s + 2].append(3 * k + s + 2)                                   # F
    for h in range(2 * k + s + 3, 3 * k + 2): lf[h].append(3 * k + s + 2 - (h - (2 * k + s + 2)))  # G
    return H, e, lf


def top4(J):
    k = J // 2; r = (k - 1) // 2; assert J == 4 * r + 2 == 2 * k
    H = [k - 1] + list(range(k + 1, 2 * k - 1)) + list(range(2 * k, 3 * k + 1))
    e = {k - 1: 2 * k + 2, 2 * k: 2 * k + 1, 2 * k + r: 3 * k + 2 - r}
    for h in range(k + 1, k + r): e[h] = 4 * k + 2 - h
    for h in range(k + r, 2 * k - 1): e[h] = 4 * k + 1 - h
    for h in range(2 * k + 1, 2 * k + r): e[h] = 6 * k + 1 - h
    for h in range(2 * k + r + 1, 3 * k + 1): e[h] = 6 * k + 2 - h
    lf = {h: [] for h in H}
    lf[k - 1].append(k - 2)
    for h in range(k + 1, k + r): lf[h].append(2 * k - 2 - h)
    lf[k + r].append(3 * k + r)
    for h in range(k + r + 1, 2 * k - 1): lf[h].append(2 * k - 1 - h)
    lf[2 * k + 1] += [2 * k - 1, 4 * k - 1]
    for h in range(2 * k + 2, 2 * k + r + 1): lf[h].append(6 * k - h)
    for h in range(2 * k + r + 1, 3 * k - 1): lf[h].append(6 * k - 1 - h)
    lf[3 * k - 1].append(k); lf[3 * k].append(4 * k)
    return H, e, lf


def check_top(J, H, e, lf):
    """Theorem 20.7 hypotheses, literally."""
    assert len(H) == J == len(set(H)) and all(1 <= h <= 2 * J for h in H) and J in H and J + 1 in H
    assert sorted(e[h] for h in H) == list(range(J + 1, 2 * J + 1))
    assert sorted(e[h] - h for h in H) == list(range(1, J + 1))
    assert e[J] == J + 1 and e[J + 1] == 2 * J
    for h in H:
        assert len(lf[h]) == (0 if h == J else 2 if h == J + 1 else 1), h
    L = sorted(x for h in H for x in lf[h])
    assert L == sorted(set(range(1, 2 * J + 1)) - set(H))
    assert sorted(abs(x - h) for h in H for x in lf[h]) == list(range(1, J + 1))


# ---------- bottom: frame + blocks --------------------------------------------------------------
def bottom(J, kind, K, blocks):
    """dict shift -> cell list.  Frames from README 22.26 (J3) and REPORT sec.2 (frame E)."""
    if kind == "J3":
        k = (J - 1) // 2
        parts = {0: [3, 4, 5], 1: [3 * k + 4], -6: [6, 8], k - 5: [7, k + 7], -(k - 4): [k + 6, 3 * k + 5]}
    else:
        k = J // 2
        parts = {0: [3, 4, 5], 1: [4 * k - 5], -6: [6, 8], k - 3: [7, k + 5], -(k - 2): [k + 4, 4 * k - 4]}
    for p, s, v, n in blocks:
        assert n >= 1
        for j in range(n):
            u, vv = s + j, v + n - 1 - j          # domino u -> target index vv
            y = 2 * vv + 1 if p == "e" else 2 * vv   # image cells (y, y+1)
            t = y - (2 * u + 1)
            assert t not in parts, ("shift reused", t)
            parts[t] = [2 * u + 1, 2 * u + 2]
    return parts


def lemmaB(J, b):
    """bp3 Lemma B: B0 element b -> (s, w) with s+w=b."""
    if J % 2 == 0:
        k = J // 2
        if b == 1: return 1, 0
        if b == 3: return 2, 1
        if b == 6: return 3, 3
        if b % 4 == 3: m = (b - 3) // 4; assert 1 <= m <= k - 1; return 2 * m + 3, 2 * m
        if b % 4 == 1: m = (b - 1) // 4; assert 2 <= m <= k - 1; return 2 * m, 2 * m + 1
    else:
        k = (J - 1) // 2
        if b == 1: return 1, 0
        if b == 3: return 2, 1
        if b == 6: return 4, 2
        if b % 4 == 3: m = (b - 3) // 4; assert 1 <= m <= k - 1; return 2 * m + 1, 2 * m + 2
        if b % 4 == 1: m = (b - 1) // 4; assert 2 <= m <= k; return 2 * m + 2, 2 * m - 1
    raise AssertionError(("not in B0", J, b))


def labelled_tree(J, M, kind, K, blocks):
    """Returns (edge list on labels, hubs) built by Lemma 22.22 + 22.1. Also checks BP_J."""
    H, e, lf = (top3(J) if kind == "J3" else top4(J)); check_top(J, H, e, lf)
    parts = bottom(J, kind, K, blocks)
    assert sorted(h - J for h in H) == sorted(parts), "shifts != hub shifts"
    assert sorted(x for P in parts.values() for x in P) == list(range(1, 2 * J + 1)), "cells"
    ws, ss, rec = [], [], {}
    for t, P in parts.items():
        h = J + t
        assert len(P) == 3 - len(lf[h]), ("part size", h)
        P = sorted(P); b = P[0]; L = P[1:]
        s_, w = lemmaB(J, b); assert s_ + w == b
        ss.append(s_); ws.append(w); rec[h] = (b, L, w)
    assert sorted(ws) == list(range(J)) and sorted(ss) == list(range(1, J)) + [J + 1]
    # BP_J literally (README): {b-w} u {b+h'} u {l+h'} = [1,3J]
    vals = sorted([rec[h][0] - rec[h][2] for h in H] + [rec[h][0] + h for h in H] + [l + h for h in H for l in rec[h][1]])
    assert vals == list(range(1, 3 * J + 1)), "BP_J"
    # Lemma 22.22 core -> Lemma 22.1 labels. coords: top c <-> label m-c ; bottom c <-> label c
    m = J * (3 + M); R = M - 2
    E = []
    for h in H:
        b, L, w = rec[h]
        c1 = J - 1 - w; c3 = h + J - 1; delta = J + e[h] - h
        lab = lambda c: m - c
        hub = lab(c3)
        E += [(0, lab(c1)), (lab(c1), b), (b, hub)]
        for f in lf[h]: E.append((hub, lab(f + J - 1)))          # top (same side) leaves
        for l in L: E.append((hub, l))                          # bottom (opposite side) leaves
        for t in range(R): E.append((hub, lab(c3 + delta + J * t)))   # dealt leaves
    return E, m


def verify_tree(E, J, M, m):
    """Direct check against the definition of S(J,3,M), centre 0, growth placement."""
    assert len(E) == m
    adj = {}
    for a, b in E:
        assert a != b
        adj.setdefault(a, []).append(b); adj.setdefault(b, []).append(a)
    assert sorted(adj) == list(range(m + 1)), "vertex labels 0..m each used"
    assert sorted(abs(a - b) for a, b in E) == list(range(1, m + 1)), "edge lengths 1..m once"
    # shape by traversal from centre 0
    seen = {0}; c = adj[0]
    assert len(c) == J
    for a in c:
        assert len(adj[a]) == 2
        seen.add(a)
        b = [x for x in adj[a] if x != 0]; assert len(b) == 1; b = b[0]
        assert len(adj[b]) == 2 and b not in seen
        seen.add(b)
        hub = [x for x in adj[b] if x != a]; assert len(hub) == 1; hub = hub[0]
        assert hub not in seen and len(adj[hub]) == M + 1
        seen.add(hub)
        for l in adj[hub]:
            if l == b: continue
            assert len(adj[l]) == 1 and l not in seen
            seen.add(l)
    assert len(seen) == m + 1, "connected, tree shape S(J,3,M)"
    # growth: longest first, each edge adds exactly one new vertex to the part already built
    bylen = {abs(a - b): (a, b) for a, b in E}
    built = set()
    for L in range(m, 0, -1):
        a, b = bylen[L]
        if not built: built = {a, b}; assert 0 in built; continue   # first edge
        assert (a in built) != (b in built), ("growth fails at length", L)
        built.add(a); built.add(b)
    # the very first edge must contain label 0? growth from the built part; also start vertex 0 present at the end
    return True


def run(J, Ms):
    pk = pick(J)
    if pk is None: return None
    kind, K, blocks, src = pk
    for M in Ms:
        E, m = labelled_tree(J, M, kind, K, blocks)
        verify_tree(E, J, M, m)
    return src


if __name__ == "__main__":
    Js = []
    for tok in sys.argv[1].split(","):
        if ":" in tok:
            a, b = map(int, tok.split(":")); Js += [j for j in range(a, b + 1)]
        else: Js.append(int(tok))
    Mmin, Mmax = int(sys.argv[2]), int(sys.argv[3])
    ok = 0; unb = []; skipped = 0
    for J in Js:
        inrange = (J % 4 == 3 and J >= 19) or (J % 4 == 2 and J >= 14)
        if not inrange: skipped += 1; continue
        try:
            src = run(J, range(Mmin, Mmax + 1))
        except AssertionError as ex:
            print("FAIL", J, repr(ex)[:200]); unb.append(J); continue
        if src is None: print("NOBUILD", J); unb.append(J)
        else: ok += 1
    print(f"verified {ok} J in claimed range, M={Mmin}..{Mmax}; failed/unbuildable: {unb}; skipped (outside range): {skipped}")
