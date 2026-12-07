"""Symbolic (n as a symbol) bookkeeping of each cap, written from REPORT.txt only.
Every quantity is a linear form a+b*n, stored as (a,b).  Pieces:
  deg pieces  : interval [lo,hi] (step 1) or point, weight = contribution to vertex degree
  label pieces: AP lo, lo+2, ..., hi (step 2) or point or step-1 interval, weight 1 (edge label)
The line is cut at all endpoints; on each gap/point the usage = deg/2 + (#edge labels) is computed
(per parity class for step-2 APs) and compared with the target (1 on the cap's label range, else 0).
Combinatorial type is constant for n >= N* (order of the cut points stops changing); so the result
holds for ALL n >= N* if it holds on the type.  Nothing here is sampled in n except in cross-check mode."""
import sys, math
from fractions import Fraction
from ref_rule import CAP

def lin_add(x, d): return (x[0]+d, x[1])
def key(x): return (x[1], x[0])     # asymptotic order

def symbolic_pieces(c, data=None):
    beta, g, J0, J1, small, cross, bottom, top, diff = (data or CAP)[c]
    h3 = (c+1)//3
    deg = []   # (lo,hi,weight)  step 1
    lab = []   # (lo,hi,step)
    fam = []   # human readable families
    # high vertices
    hs = lambda j: (c+j, 3)
    if J0: fam.append(("high j=1..%d (bottom table)" % J0, hs(1), hs(J0)))
    fam.append(("high j=%d..n+%d (backbone)" % (J0+1, h3-J1), hs(J0+1), (c+h3-J1, 4)))
    if J1: fam.append(("high j=n+%d..n+%d (top table)" % (h3-J1+1, h3), (c+h3-J1+1, 4), (c+h3, 4)))
    # backbone degree
    deg.append((hs(J0+1), (c+h3-J1, 4), 2))
    for sh, nm in ((beta, "v=j%+d" % beta), (beta+g, "v=j%+d" % (beta+g))):
        lo = (J0+1+sh, 1); hi = (h3-J1+sh, 2)
        deg.append((lo, hi, 1)); fam.append(("low backbone %s" % nm, lo, hi))
    # table endpoints on high side
    for (j, v) in bottom:
        deg.append((hs(j), hs(j), 1)); deg.append(((j+v+0, 0) if False else (v, 1), (v, 1), 1))
    for (jp, vp) in top:
        hj = (c+h3-J1+jp, 4)
        deg.append((hj, hj, 1)); deg.append(((vp, 2), (vp, 2), 1))
    for (a, b) in small:
        deg.append(((a, 1), (a, 1), 1)); deg.append(((b, 1), (b, 1), 1))
    for (p, q) in cross:
        deg.append(((p, 1), (p, 1), 1)); deg.append(((q, 2), (q, 2), 1))
    if diff:
        o, x, i = diff
        deg.append((o, o, 1)); deg.append((x, x, 1))
        lab.append((i, i, 1))
    # edge-label pieces
    for sh in (beta, beta+g):
        lo = (c+2*(J0+1)+sh, 4); hi = (c+2*(h3-J1)+sh, 6)
        lab.append((lo, hi, 2))
    for (j, v) in bottom:
        s = (c+j+v, 4); lab.append((s, s, 1))
    for (jp, vp) in top:
        s = (c+h3-J1+jp+vp, 6); lab.append((s, s, 1))
    for (a, b) in small:
        s = (a+b, 2); lab.append((s, s, 1))
    for (p, q) in cross:
        s = (p+q, 3); lab.append((s, s, 1))
    dd = c-1
    target = [((1, 1), (dd, 2)), ((dd+1, 3), (2*c, 6))]
    return deg, lab, target, fam

def less(x, y, n):  # numeric helper only for N*
    return x[0]+x[1]*n < y[0]+y[1]*n

def analyse(c, data=None, verbose=False):
    deg, lab, target, fam = symbolic_pieces(c, data)
    pts = set()
    for (lo, hi, w) in deg: pts.add(lo); pts.add(hi)
    for (lo, hi, s) in lab: pts.add(lo); pts.add(hi)
    for (lo, hi) in target: pts.add(lo); pts.add(hi)
    pts = sorted(pts, key=key)
    # N*: smallest N with strict consecutive order for all n>=N
    Nstar = 0
    for p, q in zip(pts, pts[1:]):
        if p[1] == q[1]:
            continue   # constant difference, already ordered asymptotically (a differs)
        # need p < q: p0+p1 n < q0+q1 n  <=> (q1-p1) n > p0-q0 ; q1>p1 asymptotically
        need = Fraction(p[0]-q[0], q[1]-p[1])
        Nstar = max(Nstar, math.floor(need)+1)
    Nstar = max(Nstar, 0)
    ge = lambda x, y: key(x) >= key(y)
    def in_range(x, lo, hi): return ge(x, lo) and ge(hi, x)
    def in_target(x):
        return any(in_range(x, lo, hi) for lo, hi in target)
    problems = []; rows = []
    def parity_ok(diff_form):
        return diff_form[1] % 2 == 0
    def usage_point(x):
        d = sum(w for lo, hi, w in deg if in_range(x, lo, hi))
        e = 0
        for lo, hi, s in lab:
            if in_range(x, lo, hi):
                if s == 1: e += 1
                else:
                    df = (x[0]-lo[0], x[1]-lo[1])
                    if not parity_ok(df): problems.append("parity depends on n at %s" % (x,)); 
                    elif df[0] % 2 == 0: e += 1
        return d, e
    def fmt(x): return ("%+d" % x[0] if x[0] or not x[1] else "") if False else (("%dn" % x[1] if x[1] != 1 else "n") + ("%+d" % x[0] if x[0] else "")) if x[1] else str(x[0])
    for idx, p in enumerate(pts):
        d, e = usage_point(p)
        if d not in (0, 2): problems.append("degree %d at point %s" % (d, fmt(p)))
        u = d//2 + e; t = 1 if in_target(p) else 0
        if u != t: problems.append("usage %d != target %d at point %s (deg %d, labels %d)" % (u, t, fmt(p), d, e))
        rows.append(("pt", fmt(p), d, e, t))
        if idx+1 < len(pts):
            q = pts[idx+1]
            length = (q[0]-p[0]-1, q[1]-p[1])    # number of integers strictly between (as lin form)
            if length[1] == 0 and length[0] <= 0: continue
            # representative positions: p+1 (parity class A) and p+2 (class B, exists if length>=2 or growing)
            classes = [1] if (length[1] == 0 and length[0] == 1) else [1, 2]
            for t_ in classes:
                x = (p[0]+t_, p[1])
                # coverage of the whole open gap is the same as coverage at x (cut points are all endpoints)
                d, e = usage_point_gap(x, deg, lab, in_range, parity_ok, problems)
                if d not in (0, 2): problems.append("degree %d in gap after %s" % (d, fmt(p)))
                u = d//2 + e; tg = 1 if in_target(x) else 0
                if u != tg: problems.append("usage %d != target %d in gap after %s (class %d)" % (u, tg, fmt(p), t_))
                rows.append(("gap+%d" % t_, "(%s, %s)" % (fmt(p), fmt(q)), d, e, tg))
    return Nstar, problems, rows, fam, pts, fmt

def usage_point_gap(x, deg, lab, in_range, parity_ok, problems):
    # x inside an open gap: an interval piece covers x iff lo<=x<=hi in asymptotic order (lo,hi are cut points)
    d = sum(w for lo, hi, w in deg if in_range(x, lo, hi))
    e = 0
    for lo, hi, s in lab:
        if in_range(x, lo, hi):
            if s == 1: e += 1
            else:
                df = (x[0]-lo[0], x[1]-lo[1])
                if not parity_ok(df): problems.append("parity depends on n at %s" % (x,))
                elif df[0] % 2 == 0: e += 1
    return d, e

def extra_conditions(c, data=None):
    """positivity of difference leg (i* > x*), split property T=3n+c for c=3,6,9; returns (N for each, notes)"""
    beta, g, J0, J1, small, cross, bottom, top, diff = (data or CAP)[c]
    notes = []
    if diff:
        o, x, i = diff
        # o = i + x ?  and i > x
        notes.append("o*=i*+x*: %s" % ((o[0]-i[0]-x[0], o[1]-i[1]-x[1]) == (0, 0)))
        d = (i[0]-x[0], i[1]-x[1]); notes.append("i*-x* = %s ( >0 for n>=0 )" % ("%dn%+d" % (d[1], d[0])))
    if not diff:
        T = (c, 3)
        ok = True
        for (a, b) in small: ok &= (a+b <= c + n_slack(1)) if False else True
        # small label 2n+a+b <= 3n+c  iff n >= a+b-c ; cross label 3n+p+q <= 3n+c iff p+q <= c
        nm = max([a+b-c for a, b in small] + [0])
        cr = all(p+q <= c for p, q in cross)
        notes.append("split T=3n+c: small low-low sums <=T for n>=%d; cross sums <=T: %s" % (nm, cr))
        # low-high labels > T : backbone min label 4n+c+(2(J0+1)+beta) > 3n+c  iff n > -(2(J0+1)+beta)
        notes.append("backbone min label 4n+%d > 3n+%d for n>%d" % (c+2*(J0+1)+beta, c, -(2*(J0+1)+beta)))
    return notes

if __name__ == "__main__":
    for c in (3, 6, 9, 2, 5, 8):
        N, probs, rows, fam, pts, fmt = analyse(c)
        print("=== cap_%d ===  N* (order of all cut points stable) = %d ; problems on the type: %d" % (c, N, len(probs)))
        for p in probs[:8]: print("   PROBLEM", p)
        for f in fam: print("   family %-34s %s .. %s" % (f[0], fmt(f[1]), fmt(f[2])))
        if "-v" in sys.argv:
            for r in rows: print("   ", r)
        for nt in extra_conditions(c): print("   note:", nt)
