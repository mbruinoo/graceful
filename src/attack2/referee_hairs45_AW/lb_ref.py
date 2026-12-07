#!/usr/bin/env python3
"""Referee AW: Theorem LB from the REPORT statement only.

Top block at offset m: legs hung at a centre labelled 0; labels used are exactly m+1..m+N and the
edge lengths (first edge = first label) are exactly m+1..m+N, each once; along every leg the lengths
strictly decrease outward.  N = L*k.

(1) Build the REPORT's block (bands, K-legs driven by sigma from pw_ref tables translated by a0,
    gadget table) for 3 <= m <= MMAX, L in {4,5}, s in {1,2}, and check from the definition.
(2) Gadgets symbolically in m (sympy): lengths equal the REPORT's lists, lists strictly decrease
    for all m >= 0, and gadget labels/lengths fill exactly the leftover columns.
(3) m <= 2: parse the stored search blocks in hairs45/scan_L4.out, scan_L5.out and check them.
Usage: lb_ref.py MMAX"""
import sys, re, os
sys.dont_write_bytecode = True
import sympy as sp
from pw_ref import sigma

def ok_block(L, m, legs):
    N = L * len(legs); labs, lens = [], []
    for g in legs:
        if len(g) != L: return False
        p = [0] + list(g)
        d = [abs(p[j + 1] - p[j]) for j in range(L)]
        if any(d[j] <= d[j + 1] for j in range(L - 1)): return False
        labs += g; lens += d
    want = list(range(m + 1, m + N + 1))
    return sorted(labs) == want and sorted(lens) == want

def gadget(L, s, m, k, B):
    if s == 1:
        c, e = m + 1, k
        if L == 4: return [[B(4, c), B(1, c), B(3, e), B(1, e)], [B(4, e), B(3, c), B(2, c), B(2, e)]]
        return [[B(5, e), B(3, e), B(2, c), B(3, c), B(2, e)], [B(5, c), B(1, c), B(4, e), B(1, e), B(4, c)]]
    if L == 4:
        p = m + 3
        return [[B(4, p), B(3, 1), B(1, p), B(2, 1)], [B(4, 2), B(2, 2), B(3, 2), B(2, p)], [B(4, 1), B(1, 1), B(3, p), B(1, 2)]]
    p = m + 2
    return [[B(5, k), B(2, p), B(4, k), B(3, p), B(3, 1)], [B(5, p), B(1, k), B(4, p), B(2, k), B(3, k)],
            [B(5, 1), B(1, 1), B(4, 1), B(2, 1), B(1, p)]]

def build(L, m, s, sg):
    k = 2 * m + 1 + s
    B = lambda b, r: m + (b - 1) * k + r
    a0 = 1 if s == 1 else (3 if L == 4 else 2)
    legs = []
    for r1, t1 in sg.items():
        r, t = r1 + a0 - 1, t1 + a0 - 1
        legs.append([B(4, r), B(1, t), B(3, r), B(2, t)] if L == 4 else [B(5, r), B(1, t), B(4, r), B(2, t), B(3, r)])
    return legs + gadget(L, s, m, k, B)

STATED = {  # REPORT "Gadget lengths" (excluding first lengths), as functions of (m, k)
    (1, 4): lambda m, k: [[3*k, 2*k+m+1, 2*k], [k+m+1, k, m+1]],
    (1, 5): lambda m, k: [[2*k, k+m+1, k, m+1], [4*k, 3*k+m+1, 3*k, 2*k+m+1]],
    (2, 4): lambda m, k: [[k+m+2, k+m+1, m+1], [2*k, k, m+2], [3*k, 2*k+m+2, 2*k+m+1]],
    (2, 5): lambda m, k: [[3*k+m+1, 2*k+m+1, k+m+1, m+1], [3*k+m+2, 2*k+m+2, k+m+2, k], [4*k, 3*k, 2*k, m+2]],
}

def symbolic_gadgets():
    m = sp.Symbol("m", integer=True, nonnegative=True)
    out = []
    for (s, L), f in STATED.items():
        k = 2 * m + 1 + s
        B = lambda b, r: m + (b - 1) * k + r
        G = gadget(L, s, m, k, B)
        lens = []
        for g in G:
            p = [sp.Integer(0)] + g
            raw = [sp.expand(p[j + 1] - p[j]) for j in range(L)]
            # sign of each affine step must be constant for m >= 0
            d = []
            for v in raw:
                c0, c1 = v.subs(m, 0), sp.expand(v).coeff(m, 1)
                assert (c0 > 0 and c1 >= 0) or (c0 < 0 and c1 <= 0), (s, L, v)
                d.append(v if c0 > 0 else -v)
            lens.append(d)
        stated = f(m, k)
        same = all(sp.expand(a - b) == 0 for d, st in zip(lens, stated) for a, b in zip(d[1:], st))
        # strictly decreasing for all m >= 0: each difference affine with value>0 at 0 and slope>=0
        dec = all((sp.expand(d[j] - d[j + 1]).subs(m, 0) > 0 and sp.expand(d[j] - d[j + 1]).coeff(m, 1) >= 0)
                  for d in lens for j in range(L - 1))
        # columns: labels of gadget = bands 1..L on columns P ; lengths (non-first) = columns {m+1..m+s, k} minus tops
        P = {1: [m + 1, k], 2: ([1, 2, m + 3] if L == 4 else [1, m + 2, k])}[s]
        labs = sorted([sp.expand(v) for g in G for v in g], key=lambda e: e.subs(m, 100))
        want = sorted([sp.expand(B(b, r)) for b in range(1, L + 1) for r in P], key=lambda e: e.subs(m, 100))
        labok = all(sp.expand(u - v) == 0 for u, v in zip(labs, want))
        cols = [m + j for j in range(1, s + 1)] + [k]
        nl = sorted([sp.expand(v) for d in lens for v in d[1:]], key=lambda e: e.subs(m, 100))
        wl = sorted([sp.expand(c + i * k) for c in cols for i in range(L - 1)], key=lambda e: e.subs(m, 100))
        lenok = all(sp.expand(u - v) == 0 for u, v in zip(nl, wl))
        out.append(((s, L), same, dec, labok, lenok))
    return out

def stored_small():
    here = os.path.dirname(os.path.abspath(__file__))
    found = {}
    for L in (4, 5):
        fn = os.path.join(here, "..", "explore", "hairs45", f"scan_L{L}.out")
        for line in open(fn):
            mt = re.match(r"L=(\d+) m=(\d+) k=(\d+) SAT (.*)$", line.strip())
            if not mt: continue
            LL, m, k = int(mt[1]), int(mt[2]), int(mt[3])
            if m <= 2 and k in (2 * m + 2, 2 * m + 3):
                legs = eval(mt[4])
                found[(LL, m, k)] = (len(legs) == k and ok_block(LL, m, legs))
    return found

if __name__ == "__main__":
    MM = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    bad = []
    for m in range(3, MM + 1):
        sg = sigma(m)
        for L in (4, 5):
            for s in (1, 2):
                legs = build(L, m, s, sg)
                if not (len(legs) == 2 * m + 1 + s and ok_block(L, m, legs)): bad.append((L, m, s))
    print(f"explicit blocks, 3 <= m <= {MM}, L=4,5, s=1,2: failures {bad[:10]} ({len(bad)})")
    print("example m=3 L=4 s=1:", build(4, 3, 1, sigma(3)))
    for row in symbolic_gadgets():
        print("gadget (s,L)=%s: stated lengths match %s, decreasing for all m>=0 %s, labels fill P-columns %s, lengths fill leftover columns %s" % row)
    sm = stored_small()
    need = [(L, m, k) for L in (4, 5) for m in (0, 1, 2) for k in (2 * m + 2, 2 * m + 3)]
    print("stored m<=2 blocks:", {t: sm.get(t, "MISSING") for t in need})
    # also: does the explicit frame itself work at m = 0, 1, 2 with any sigma? (P_0 empty; m=1,2 have no sigma)
    for L in (4, 5):
        for s in (1, 2):
            print(f"frame at m=0, L={L}, s={s} (gadget only):", ok_block(L, 0, build(L, 0, s, {})))
