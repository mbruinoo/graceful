#!/usr/bin/env python3
"""Lines k = 2m+2 (s=1) and k = 2m+3 (s=2) for equal legs of length L = 4 or 5: band frame + gadget.
k = 2m+1+s, bands B_b = [m+(b-1)k+1, m+bk], B_b.r = m+(b-1)k+r (r in [1,k]).
Punctured window: R = [a, a+2m] minus {a+m}, sigma a permutation of R with jumps r - sigma(r) = [-m,m] minus {0}
(pwfam.py families, else CP-SAT).  K-leg for r in R, t = sigma(r):
   L=4: (B4.r, B1.t, B3.r, B2.t)      L=5: (B5.r, B1.t, B4.r, B2.t, B3.r)
Gadgets on P = [1,k] minus R:
 s=1 (a=1, P={c,e}, c=m+1, e=2m+2):
   L=4: (B4.c, B1.c, B3.e, B1.e), (B4.e, B3.c, B2.c, B2.e)
   L=5: (B5.e, B3.e, B2.c, B3.c, B2.e), (B5.c, B1.c, B4.e, B1.e, B4.c)
 s=2, L=4 (a=3, P={1,2,p}, p=m+3): (B4.p, B3.1, B1.p, B2.1), (B4.2, B2.2, B3.2, B2.p), (B4.1, B1.1, B3.p, B1.2)
 s=2, L=5 (a=2, P={1,p,k}, p=m+2):  (B5.k, B2.p, B4.k, B3.p, B3.1), (B5.p, B1.k, B4.p, B2.k, B3.k),
                                     (B5.1, B1.1, B4.1, B2.1, B1.p)
Usage: lines.py MMAX     (builds and checks from the definition every case 3 <= m <= MMAX)"""
import sys
sys.dont_write_bytecode = True
from cpsat import check
import pwfam

def pw_sigma(m):
    sg = pwfam.sigma(m)
    if sg is not None: return sg, "family"
    if "--family-only" in sys.argv: raise SystemExit(f"no family sigma at m={m}")
    from ortools.sat.python import cp_model
    R = [r for r in range(1, 2 * m + 2) if r != m + 1]
    M = cp_model.CpModel()
    x = {r: M.NewIntVarFromDomain(cp_model.Domain.FromValues(R), "") for r in R}
    M.AddAllDifferent(list(x.values()))
    j = []
    for r in R:
        v = M.NewIntVarFromDomain(cp_model.Domain.FromValues([d for d in range(-m, m + 1) if d]), "")
        M.Add(v == r - x[r]); j.append(v)
    M.AddAllDifferent(j)
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = 120; S.parameters.num_workers = 4
    assert S.Solve(M) in (cp_model.OPTIMAL, cp_model.FEASIBLE), m
    return {r: S.Value(x[r]) for r in R}, "solver"

def block(L, m, s, sg):
    k = 2 * m + 1 + s
    B = lambda b, r: m + (b - 1) * k + r
    a = {1: 1, 2: 3 if L == 4 else 2}[s]
    legs = []
    for r0, t0 in sg.items():
        r, t = r0 + a - 1, t0 + a - 1
        legs.append([B(4, r), B(1, t), B(3, r), B(2, t)] if L == 4 else [B(5, r), B(1, t), B(4, r), B(2, t), B(3, r)])
    if s == 1:
        c, e = m + 1, 2 * m + 2
        legs += ([[B(4, c), B(1, c), B(3, e), B(1, e)], [B(4, e), B(3, c), B(2, c), B(2, e)]] if L == 4 else
                 [[B(5, e), B(3, e), B(2, c), B(3, c), B(2, e)], [B(5, c), B(1, c), B(4, e), B(1, e), B(4, c)]])
    elif L == 4:
        p = m + 3
        legs += [[B(4, p), B(3, 1), B(1, p), B(2, 1)], [B(4, 2), B(2, 2), B(3, 2), B(2, p)], [B(4, 1), B(1, 1), B(3, p), B(1, 2)]]
    else:
        p = m + 2
        legs += [[B(5, k), B(2, p), B(4, k), B(3, p), B(3, 1)], [B(5, p), B(1, k), B(4, p), B(2, k), B(3, k)],
                 [B(5, 1), B(1, 1), B(4, 1), B(2, 1), B(1, p)]]
    return legs

if __name__ == "__main__":
    MM = int(sys.argv[1]); src = {}
    for m in range(3, MM + 1):
        sg, how = pw_sigma(m); src[how] = src.get(how, 0) + 1
        for L in (4, 5):
            for s in (1, 2):
                legs = block(L, m, s, sg)
                assert len(legs) == 2 * m + 1 + s and check(L, m, legs), (L, m, s)
    print(f"lines k=2m+2, 2m+3 for L=4,5: all valid for 3 <= m <= {MM}; sigma sources {src}")
