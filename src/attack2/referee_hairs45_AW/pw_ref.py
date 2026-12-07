#!/usr/bin/env python3
"""Referee AW: Theorem PW (punctured window) from the REPORT tables only.

Tables are transcribed from hairs45/REPORT.md (r-ranges and shifts d, affine in a, m = 4a+res).
tau(r) = r + d on each run; sigma(r) = 2m+2 - tau(r).

(A) Symbolic proof by generating functions (independent of pwproof.py's chain method):
    with X = x^a, sum_{r=lo}^{hi} x^r = (x^lo - x^(hi+1))/(1-x) whenever hi >= lo-1.
    So, for every a with all runs satisfying hi >= lo-1, the multiset of domain values equals
    R_m iff  sum_runs (x^lo - x^(hi+1)) == x - x^(m+1) + x^(m+2) - x^(2m+2)   (Laurent identity in X, x).
    Same for images (x^(lo+d) ...) and for sums 2r+d (step 2, multiply by 1-x^2).
    Coefficients of the run sums are 0/1-valued (each run is a set), so equality of these Laurent
    polynomials as formal objects in (X, x) gives the identity at every integer a.  Then the multiset
    equals the target set, and a multiset equal to a set has no repeats: domain, image and sums tile.
(B) Numeric: build sigma for 3 <= m <= MMAX from the tables and check the statement directly.
Usage: pw_ref.py MMAX"""
import sys
import sympy as sp

# (lo, hi, d) as (c, e) pairs meaning c*a + e ; transcribed from REPORT.md
T = {
 3: [((0,1),(2,2),(6,5)), ((2,3),(3,2),(2,2)), ((3,3),(4,3),(-2,-1)), ((4,5),(5,5),(-4,-4)),
     ((5,6),(6,6),(0,-1)), ((6,7),(8,7),(-4,-4))],
 0: [((0,1),(2,-2),(6,3)), ((2,-1),(2,-1),(4,2)), ((2,0),(4,-2),(0,2)), ((4,-1),(4,0),(2,3)),
     ((4,2),(5,2),(-4,-1)), ((5,3),(6,2),(0,-2)), ((6,3),(7,1),(-2,-1)), ((7,2),(8,1),(-6,0))],
 1: [((0,1),(1,0),(4,2)), ((1,1),(1,1),(4,2)), ((1,2),(2,1),(2,-1)), ((2,2),(2,2),(6,1)),
     ((2,3),(4,1),(4,0)), ((4,3),(4,3),(4,-1)), ((4,4),(5,2),(-2,-2)), ((5,3),(6,1),(0,1)),
     ((6,2),(8,2),(-6,-1)), ((8,3),(8,3),(-4,-2))],
 2: [((0,1),(1,0),(4,3)), ((1,1),(2,0),(2,2)), ((2,1),(4,2),(4,3)), ((4,4),(5,4),(-2,-4)),
     ((5,5),(6,3),(0,0)), ((6,4),(7,3),(-6,-3)), ((7,4),(7,4),(-2,0)), ((7,5),(7,6),(-4,-4)),
     ((7,7),(8,5),(-6,-6))],
}

a, X, x = sp.symbols("a X x")

def mono(c, e, var=x, Xv=X):   # var^(c*a+e) with Xv = var^a
    return Xv ** c * var ** e

def add(p, q): return (p[0] + q[0], p[1] + q[1])

def symbolic(res):
    m = (4, res)
    runs = T[res]
    dom = sum(mono(*lo) - mono(*add(hi, (0, 1))) for lo, hi, d in runs)
    img = sum(mono(*add(lo, d)) - mono(*add(add(hi, d), (0, 1))) for lo, hi, d in runs)
    # sums 2r+d, r in [lo,hi]: (x^(2lo+d) - x^(2hi+2+d)) / (1 - x^2)
    sm = sum(mono(2 * lo[0] + d[0], 2 * lo[1] + d[1]) - mono(2 * hi[0] + d[0], 2 * hi[1] + 2 + d[1]) for lo, hi, d in runs)
    tgtR = x - mono(4, res + 1) + mono(4, res + 2) - mono(8, 2 * res + 2)
    tgtS = (1 + x) * (mono(4, res + 2) - mono(12, 3 * res + 3)) - (1 - x ** 2) * mono(8, 2 * res + 2)
    ok = all(sp.expand(u - v) == 0 for u, v in ((dom, tgtR), (img, tgtR), (sm, tgtS)))
    # least a0 with hi - lo + 1 >= 0 for all runs and all a >= a0 (affine, slope must be >= 0)
    a0 = 0
    for lo, hi, d in runs:
        c, e = hi[0] - lo[0], hi[1] - lo[1] + 1
        assert c >= 0, (res, lo, hi)
        while c * a0 + e < 0: a0 += 1
    # slopes: 0/1 coefficient claim needs each run to be a genuine (possibly empty) interval: done.
    return ok, a0

def sigma(m):
    res, A = m % 4, m // 4
    R = [r for r in range(1, 2 * m + 2) if r != m + 1]
    tau = {}
    for lo, hi, d in T[res]:
        L, H, D = lo[0] * A + lo[1], hi[0] * A + hi[1], d[0] * A + d[1]
        for r in range(L, H + 1):
            if r in tau: return None
            tau[r] = r + D
    if sorted(tau) != R: return None
    return {r: 2 * m + 2 - tau[r] for r in R}

def valid(m, sg):
    R = [r for r in range(1, 2 * m + 2) if r != m + 1]
    if sg is None or sorted(sg) != R or sorted(sg.values()) != R: return False
    return sorted(r - sg[r] for r in R) == [j for j in range(-m, m + 1) if j]

if __name__ == "__main__":
    MM = int(sys.argv[1]) if len(sys.argv) > 1 else 4000
    for res in (0, 1, 2, 3):
        ok, a0 = symbolic(res)
        print(f"res {res}: Laurent identities {'hold' if ok else 'FAIL'}; all runs are intervals (hi >= lo-1) for a >= {a0}, i.e. m >= {4*a0+res}")
    bad = [m for m in range(3, MM + 1) if not valid(m, sigma(m))]
    print(f"numeric: 3 <= m <= {MM}: failures {bad[:20]} ({len(bad)})")
    print("m=1,2 (excluded):", [valid(m, sigma(m)) for m in (1, 2)])
