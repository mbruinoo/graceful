"""Parametric run search in the anchor-triomino frame (topblock2 C3), with loops.
Instance: (m, P, nl) -> anchors j=1..P (label m+j), k = 2P - nl, cells U=[lo,hi],
lo = m+P+1, hi = m+2k.  A run r of length L (i = 0..L-1), type
  '+' : p=m+a+i, y=lo+Y+i, s=m+S+i   cells y, y+p, y+s
  '-' : p=m+a+i, y=lo+Y+i, s=m+S-i   cells y, y-s, y+p
  'L' : p=m+a+i, loop                cell 2p
Each of a, L, Y, S is c0 + c1*u + c2*v where (u, v) are the instance coordinates.
Find coefficients making every instance a valid tiling."""
import sys, json
from ortools.sat.python import cp_model

def build(instances, types, cb=(-40, 40), cr=(-4, 4), time=300, workers=8, fixed=None, verbose=False):
    M = cp_model.CpModel()
    R = len(types)
    coef = {}
    for r in range(R):
        for f in "aLYS":
            for d in range(3):
                lo_, hi_ = cb if d == 0 else cr
                coef[r, f, d] = M.NewIntVar(lo_, hi_, f"{f}{r}_{d}")
            if types[r] == 'L' and f in "YS":
                for d in range(3): M.Add(coef[r, f, d] == 0)
    if fixed:
        for (r, f, d), val in fixed.items(): M.Add(coef[r, f, d] == val)
    for (m, P, nl, u, v) in instances:
        k = 2*P - nl; lo = m+P+1; hi = m+2*k
        val = {(r, f): sum(coef[r, f, d]*c for d, c in enumerate((1, u, v))) for r in range(R) for f in "aLYS"}
        Lv = {}
        for r in range(R):
            L = M.NewIntVar(1, P, ""); M.Add(L == val[r, 'L']); Lv[r] = L
        # anchors
        anch = {j: [] for j in range(1, P+1)}; svals = {j: [] for j in range(1, P+1)}
        cells = {z: [] for z in range(lo, hi+1)}
        def prog(r, start_expr, step, dom, bucket, absolute_lo=0):
            """membership booleans of progression start, start+step, ... (L terms) in dom"""
            A = M.NewIntVar(-10*hi, 10*hi, "")
            M.Add(A == start_expr)
            last = M.NewIntVar(-10*hi, 10*hi, "")
            M.Add(last == A + step*(Lv[r]-1))
            lo_d, hi_d = min(dom), max(dom)
            if step > 0:
                M.Add(A >= lo_d); M.Add(last <= hi_d)
            else:
                M.Add(last >= lo_d); M.Add(A <= hi_d)
            bs = []
            if abs(step) == 2:
                h = M.NewIntVar(-10*hi, 10*hi, ""); par = M.NewBoolVar("")
                M.Add(A == 2*h + par)
            for z in dom:
                b = M.NewBoolVar("")
                if step > 0:
                    M.Add(A <= z).OnlyEnforceIf(b); M.Add(z <= last).OnlyEnforceIf(b)
                else:
                    M.Add(last <= z).OnlyEnforceIf(b); M.Add(z <= A).OnlyEnforceIf(b)
                if abs(step) == 2:
                    if z % 2: M.AddImplication(b, par)
                    else: M.AddImplication(b, par.Not())
                bucket[z].append(b); bs.append(b)
            M.Add(sum(bs) == Lv[r])
        for r, t in enumerate(types):
            a = val[r, 'a']; Y = val[r, 'Y']; S = val[r, 'S']
            prog(r, a, 1, range(1, P+1), anch)
            if t == 'L':
                prog(r, a, 1, range(1, P+1), svals)
                prog(r, 2*m + 2*a, 2, range(lo, hi+1), cells)
                continue
            prog(r, S, 1 if t == '+' else -1, range(1, P+1), svals)
            prog(r, lo + Y, 1, range(lo, hi+1), cells)
            if t == '+':
                prog(r, lo + Y + m + a, 2, range(lo, hi+1), cells)
                prog(r, lo + Y + m + S, 2, range(lo, hi+1), cells)
            else:
                prog(r, lo + Y - m - S, 2, range(lo, hi+1), cells)
                prog(r, lo + Y + m + a, 2, range(lo, hi+1), cells)
        for bucket in (anch, svals, cells):
            for z, bs in bucket.items(): M.AddExactlyOne(bs)
    # mild objective: small coefficients
    absv = []
    for key, var in coef.items():
        if key[2] > 0:
            w = M.NewIntVar(0, 10, ""); M.AddAbsEquality(w, var); absv.append(w)
    M.Minimize(sum(absv))
    S_ = cp_model.CpSolver(); S_.parameters.max_time_in_seconds = time; S_.parameters.num_workers = workers
    S_.parameters.log_search_progress = verbose
    r = S_.Solve(M)
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return None if r == cp_model.INFEASIBLE else "unknown"
    return {f"{r},{f}": [S_.Value(coef[r, f, d]) for d in range(3)] for r in range(R) for f in "aLYS"}, r == cp_model.OPTIMAL

def realise(sol, types, m, P, nl, u, v):
    legs = []
    for r, t in enumerate(types):
        g = lambda f: sum(c*x for c, x in zip(sol[f"{r},{f}"], (1, u, v)))
        a, L, Y, S = g('a'), g('L'), g('Y'), g('S')
        lo = m + P + 1
        for i in range(L):
            p = m + a + i
            if t == 'L': legs.append((2*p, p)); continue
            y = lo + Y + i
            s = m + S + i if t == '+' else m + S - i
            legs.append((y + p, p)); legs.append((y + s if t == '+' else y - s, y))
    return legs

def show(sol, types):
    for r, t in enumerate(types):
        print("  run", r, t, "  ".join(f"{f}={sol[f'{r},{f}']}" for f in "aLYS"))
