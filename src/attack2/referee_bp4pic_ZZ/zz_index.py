"""Referee ZZ: independent check of a block table against the index problem.

Index sets (bp4 REPORT §3, kind J3, J = 4K+3; bp5 REPORT §2, kind J2, J = 4K+2)
are written out here from the reports' text, not imported.

A block (part, s, v, n) maps u = s+j -> v+n-1-j (j = 0..n-1); displacement v' - u.
Table row: (part, s0, v0, n0, a_s, a_v, a_n); at step i: s0 + i a_s, ...;  K = K0 + D i.

Usage: python3 zz_index.py <table.json> [kind J3|J2] [imax]
Checks:
 (1) exact partition of U, V_o, V_e, D_o, D_e (as multisets) for i = 0..imax;
 (2) a stability bound i0: past i0 every pair of end-point functions with different
     slopes is at least 3 apart and in a fixed order, so the multiplicity pattern
     depends only on i mod 2; the exact check covers i <= i0 + 2 for both parities.
"""
import json, sys
from collections import Counter


def sets(kind, K):
    R = lambda a, b: set(range(a, b + 1))
    if kind == "J3":
        U = {0} | R(4, K + 2) | R(K + 4, 3 * K + 2) | R(3 * K + 4, 4 * K + 2)
        Vo = {3, 4} | R(K + 2, 2 * K + 1) | R(2 * K + 6, 3 * K + 3)
        Ve = R(5, K) | {2 * K + 2, 2 * K + 3, 2 * K + 4} | R(3 * K + 4, 4 * K + 2)
        Do = R(-K, K + 1) - {1, 2 - K}
        De = R(-K, K) - {0, -3, K - 2}
    else:
        U = {0} | R(4, K + 1) | R(K + 3, 4 * K - 2) | {4 * K, 4 * K + 1}
        Vo = R(K + 3, 2 * K + 1) | R(3 * K + 1, 4 * K - 1)
        Ve = R(3, K + 1) | R(2 * K + 2, 3 * K - 1) | {4 * K, 4 * K + 1}
        Do = R(2 - K, K + 1) - {0, 1}
        De = R(-K - 1, K) - {0, -3, K - 1}
    return U, Vo, Ve, Do, De


def blocks_at(tab, i):
    return [(b[0], b[1] + i * b[4], b[2] + i * b[5], b[3] + i * b[6]) for b in tab["blocks"]]


def check(tab, kind, i):
    K = tab["K0"] + tab["D"] * i
    U, Vo, Ve, Do, De = sets(kind, K)
    src, tgt, dis = Counter(), {"o": Counter(), "e": Counter()}, {"o": Counter(), "e": Counter()}
    for p, s, v, n in blocks_at(tab, i):
        if n < 1:
            return False, "empty block"
        for j in range(n):
            u, w = s + j, v + n - 1 - j
            src[u] += 1; tgt[p][w] += 1; dis[p][w - u] += 1
    ok = (src == Counter(U) and tgt["o"] == Counter(Vo) and tgt["e"] == Counter(Ve)
          and dis["o"] == Counter(Do) and dis["e"] == Counter(De))
    return ok, K


def endpoints(tab, kind):
    """All end points as linear functions (c0, c1) of i."""
    D, K0 = tab["D"], tab["K0"]
    lin = []
    for p, s, v, n, a_s, a_v, a_n in tab["blocks"]:
        S, V, N = (s, a_s), (v, a_v), (n, a_n)
        lin += [S, (s + n - 1, a_s + a_n), V, (v + n - 1, a_v + a_n),
                (v - s - n + 1, a_v - a_s - a_n), (v - s + n - 1, a_v - a_s + a_n)]
    # set boundaries: c*K + d = c*K0 + d + c*D*i
    for c in range(-2, 6):
        for d in range(-8, 9):
            lin.append((c * K0 + d, c * D))
    return lin


def stability(tab, kind):
    lin = sorted(set(endpoints(tab, kind)))
    i0 = 0
    for a in range(len(lin)):
        for b in range(a + 1, len(lin)):
            (c0, c1), (d0, d1) = lin[a], lin[b]
            if c1 == d1:
                continue
            # |(c0-d0) + (c1-d1) i| >= 3 for all i >= t
            dc, ds = c0 - d0, c1 - d1
            if ds < 0:
                dc, ds = -dc, -ds
            t = 0
            while dc + ds * t < 3:
                t += 1
            i0 = max(i0, t)
    return i0


if __name__ == "__main__":
    tab = json.load(open(sys.argv[1]))
    kind = sys.argv[2] if len(sys.argv) > 2 else tab.get("kind", "J3")
    imax = int(sys.argv[3]) if len(sys.argv) > 3 else 500
    bad = [i for i in range(imax + 1) if not check(tab, kind, i)[0]]
    i0 = stability(tab, kind)
    print(f"{sys.argv[1]} kind {kind}: K = {tab['K0']}+{tab['D']}i, i = 0..{imax}: failures {bad[:10]} ({len(bad)})")
    print(f"  stability bound i0 = {i0}; exact range covers i0+2: {imax >= i0 + 2}")
