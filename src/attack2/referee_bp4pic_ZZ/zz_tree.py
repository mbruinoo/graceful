"""Referee ZZ: build S(J,3,M) from a J3 block table and check it from the definitions.

Chain (each step written from the README / reports' text, no code reused):
  table -> domino shifts (bp4 §3 index form) + frame of bp4 Lemma F
        -> fibres of BP_J; check phi(x) = x + t(x) is a bijection [1,2J] -> {0} u [2,2J],
           each t in [-k,k] used by one fibre, P = {3,4,5} has t = 0, Q has t = 1
        -> minima = B0; w from bp3 Lemma B (J = 2k+1)
        -> core data of Lemma 22.22 with the Family 3 top of Theorem 20.8
        -> Lemma 22.1 labels for hub size M
        -> check: labels = [0,m] distinct, lengths = [1,m] distinct, shape S(J,3,M),
           centre label 0, growth order (edges longest first, each but the first meets
           the tree built so far in exactly one vertex).
Usage: python3 zz_tree.py table.json J1,J2,... [Mmax]
"""
import json, sys


def family3(J):
    k = (J - 1) // 2; s = (k - 1) // 2
    assert J == 4 * s + 3 and s >= 1
    H = list(range(k + 1, 3 * k + 2))
    e = {h: (4 * k + 3 - h if h <= 2 * k + 1 else 6 * k + 4 - h) for h in H}
    leaves = {h: [] for h in H}
    for j, h in enumerate(range(k + 1, k + s + 2)):       # A: hubs up, leaves down from k-1
        leaves[h].append(k - 1 - j)
    leaves[k + s + 2].append(3 * k + s + 3)               # B
    for j, h in enumerate(range(k + s + 3, 2 * k + 1)):   # C: leaves s-1 down to 1
        leaves[h].append(s - 1 - j)
    leaves[2 * k + 2] += [k, 4 * k + 2]                   # D
    for j, h in enumerate(range(2 * k + 3, 2 * k + s + 2)):  # E: leaves 4k+1 down
        leaves[h].append(4 * k + 1 - j)
    leaves[2 * k + s + 2].append(3 * k + s + 2)           # F
    for j, h in enumerate(range(2 * k + s + 3, 3 * k + 2)):  # G: leaves 3k+s+1 down
        leaves[h].append(3 * k + s + 1 - j)
    # check Theorem 20.7 hypotheses
    assert sorted(e.values()) == list(range(J + 1, 2 * J + 1))
    assert sorted(e[h] - h for h in H) == list(range(1, J + 1))
    assert e[J] == J + 1 and e[J + 1] == 2 * J
    allf = sorted(f for h in H for f in leaves[h])
    assert allf == sorted(set(range(1, 2 * J + 1)) - set(H)), "leaves"
    assert sorted(abs(f - h) for h in H for f in leaves[h]) == list(range(1, J + 1))
    assert leaves[J] == [] and len(leaves[J + 1]) == 2 and all(len(leaves[h]) == 1 for h in H if h not in (J, J + 1))
    return H, e, leaves


def lemmaB(J):
    k = (J - 1) // 2
    mp = {1: (1, 0), 3: (2, 1), 6: (4, 2)}
    for m in range(1, k):
        mp[4 * m + 3] = (2 * m + 1, 2 * m + 2)
    for m in range(2, k + 1):
        mp[4 * m + 1] = (2 * m + 2, 2 * m - 1)
    return mp


def fibres(tab, i):
    K = tab["K0"] + tab["D"] * i
    J = 4 * K + 3; k = 2 * K + 1
    fib = {0: [3, 4, 5], 1: [3 * k + 4], -6: [6, 8], k - 5: [7, k + 7], -(k - 4): [k + 6, 3 * k + 5]}
    for p, s, v, n, a_s, a_v, a_n in tab["blocks"]:
        s += i * a_s; v += i * a_v; n += i * a_n
        for j in range(n):
            u, w = s + j, v + n - 1 - j
            t = 2 * (w - u) - 1 if p == "o" else 2 * (w - u)
            assert t not in fib, ("shift reused", t)
            fib[t] = [2 * u + 1, 2 * u + 2]
    return J, k, fib


def build(tab, i, Mlist):
    J, k, fib = fibres(tab, i)
    assert sorted(fib) == list(range(-k, k + 1)), "shifts"
    cells = sorted(x for f in fib.values() for x in f)
    assert cells == list(range(1, 2 * J + 1)), "cells"
    img = sorted(x + t for t, f in fib.items() for x in f)
    assert img == [0] + list(range(2, 2 * J + 1)), "phi"
    H, e, top = family3(J)
    mp = lemmaB(J)
    Sp = list(range(1, J)) + [J + 1]
    B = sorted(min(f) for f in fib.values())
    assert B == sorted(mp), "minima != B0"
    assert sorted(s for s, w in mp.values()) == Sp and sorted(w for s, w in mp.values()) == list(range(J))
    for b, (s, w) in mp.items():
        assert s + w == b
    core = []
    for t, f in fib.items():
        h = J + t
        b = min(f); L = sorted(set(f) - {b})
        assert len(L) == 2 - len(top[h])
        w = mp[b][1]
        core.append(dict(c=[J - 1 - w, b, h + J - 1], topleaves=[x + J - 1 for x in top[h]],
                         botleaves=L, delta=J + e[h] - h))
    res = []
    for M in Mlist:
        res.append(check_tree(J, M, core))
    return J, res


def check_tree(J, M, core):
    m = J * (3 + M); R = M - 2
    lab_top = lambda u: m - u
    edges = []; labels = [0]
    for st in core:
        c1, c2, c3 = st["c"]
        v1, v2, v3 = lab_top(c1), c2, lab_top(c3)
        labels += [v1, v2, v3]
        edges += [(0, v1), (v1, v2), (v2, v3)]
        lv = [lab_top(x) for x in st["topleaves"]] + list(st["botleaves"]) + \
             [lab_top(c3 + st["delta"] + J * t) for t in range(R)]
        assert len(lv) == M
        labels += lv
        edges += [(v3, x) for x in lv]
    ok_lab = sorted(labels) == list(range(m + 1))
    ok_len = sorted(abs(a - b) for a, b in edges) == list(range(1, m + 1))
    # shape: centre 0 has J neighbours; each is a path of 3 then M leaves (by construction, distinct labels)
    ok_shape = ok_lab and len(edges) == m and sum(1 for a, b in edges if a == 0) == J
    used = set(); ok_grow = True
    for a, b in sorted(edges, key=lambda ab: -abs(ab[0] - ab[1])):
        if used and ((a in used) == (b in used)):
            ok_grow = False; break
        used |= {a, b}
    first = max(edges, key=lambda ab: abs(ab[0] - ab[1]))
    ok_centre = 0 in first
    return (M, ok_lab and ok_len and ok_shape and ok_grow and ok_centre)


if __name__ == "__main__":
    tab = json.load(open(sys.argv[1]))
    Js = [int(x) for x in sys.argv[2].split(",")]
    Mmax = int(sys.argv[3]) if len(sys.argv) > 3 else 4
    for J in Js:
        K = (J - 3) // 4
        assert 4 * K + 3 == J and (K - tab["K0"]) % tab["D"] == 0 and K >= tab["K0"]
        i = (K - tab["K0"]) // tab["D"]
        print(build(tab, i, range(2, Mmax + 1)))
