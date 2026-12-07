"""Referee ZZ: which blocks grow, and is each a half-quarter mirror?

For each table, every block is written as linear functions of K:
  source [s, s+n-1], target [v, v+n-1], mirror sum sigma = s + v + n - 1 (u + image).
A growing block is a 'half-quarter mirror' of quarter q (q = 0..3) when, as K -> oo,
  sigma / K -> 2q+1, and {source, target} = {[qK, (q+1/2)K], [(q+1/2)K, (q+1)K]}
in K-slopes (constants ignored).  Repairs = non-growing blocks; arcs = sum of their n.
"""
import json, sys
from fractions import Fraction as F

TABLES = [
    ("bp4 fam_K1mod4", "../explore/bp4/fam_K1mod4.json", "J3"),
    ("bp5 fam_K1mod4", "../explore/bp5/fam_K1mod4.json", "J3"),
    ("bp5 A", "../explore/bp5/famA_J3_Kodd.json", "J3"),
    ("bp5 B", "../explore/bp5/famB_J3_Keven.json", "J3"),
    ("bp5 C", "../explore/bp5/famC_J2_Kodd.json", "J2"),
    ("bp5 D", "../explore/bp5/famD_J2_Keven.json", "J2"),
    ("bp5 fam_Kodd", "../explore/bp5/fam_Kodd.json", "J3"),
    ("bp5 fam_Keven", "../explore/bp5/fam_Keven.json", "J3"),
    ("bp4pic fam_oddK18", "../explore/bp4pic/fam_oddK18.json", "J3"),
]


def lin(c0, a, K0, D):
    """c0 + a*(K-K0)/D as (slope, const)."""
    sl = F(a, D)
    return (sl, c0 - sl * K0)


def fmt(x):
    sl, c = x
    s = "" if sl == 0 else (f"{sl}K" if sl != 1 else "K")
    if c or not s:
        s += f"{'+' if c >= 0 and s else ''}{c}"
    return s


def analyse(name, path, kind, base):
    try:
        tab = json.load(open(base + "/" + path))
    except FileNotFoundError:
        print(f"{name}: missing"); return
    K0, D = tab["K0"], tab["D"]
    grow = []; rep_blocks = 0; arcs = 0
    for p, s, v, n, a_s, a_v, a_n in tab["blocks"]:
        if a_n == 0:
            rep_blocks += 1; arcs += n; continue
        S, V, N = lin(s, a_s, K0, D), lin(v, a_v, K0, D), lin(n, a_n, K0, D)
        sig = (S[0] + V[0] + N[0], S[1] + V[1] + N[1] - 1)
        src = (S[0], S[0] + N[0]); tgt = (V[0], V[0] + N[0])
        q = (sig[0] - 1) / 2
        mirror = (sig[0] in (1, 3, 5, 7) and
                  sorted([src, tgt]) == [(q, q + F(1, 2)), (q + F(1, 2), q + 1)])
        direction = "fwd" if src[0] < tgt[0] else "back"
        grow.append((q, p, direction, fmt(sig), (sig[1] - (2 * q + 1) * 0), mirror,
                     f"src[{fmt(S)}, {fmt((S[0]+N[0], S[1]+N[1]-1))}] tgt[{fmt(V)}, {fmt((V[0]+N[0], V[1]+N[1]-1))}] n={fmt(N)}", sig))
    grow.sort()
    print(f"== {name}: {len(tab['blocks'])} blocks, growing {len(grow)}, repair blocks {rep_blocks}, repair arcs {arcs}")
    for q, p, d, sig, _, mir, desc, _s in grow:
        print(f"   quarter {q}  part {p}  {d:4s} sigma={sig:10s} mirror={mir}  {desc}")
    parts = {}
    for q, p, *_ in grow:
        parts.setdefault(q, set()).add(p)
    print("   quarter -> parts:", {str(k): "".join(sorted(v)) for k, v in sorted(parts.items())})
    # parity rule: within a part, the two fwd (and the two back) mirrors have sigma of
    # opposite parity, evaluated at K = K0 and K0 + D (the parity class of the table)
    rule = True
    for par in "oe":
        for d in ("fwd", "back"):
            sel = [g for g in grow if g[1] == par and g[2] == d]
            for KK in (K0, K0 + D):
                pars = {int(g[7][0] * KK + g[7][1]) % 2 for g in sel}
                rule &= (len(sel) == 2 and pars == {0, 1})
    print("   parity rule (two fwd / two back mirrors per part have opposite sigma parity):", rule)
    return grow


if __name__ == "__main__":
    base = __file__.rsplit("/", 1)[0]
    for t in TABLES:
        analyse(*t, base)
