# usub.py -- the upper subproblem U(t, jp) of the one-swap design for k = 4t+3 (mirrored coordinates):
# hubs i in [1,4t-1] u {4t+1, 4t+3}, leaves j in {0} u [2,4t+2] - {jp}, sums i+j = odd 3..4t+7 u even 4t+8..8t+4, minus 6t+3+jp.
import sys
from ortools.sat.python import cp_model
def data(t, jp):
    I = list(range(1, 4*t)) + [4*t+1, 4*t+3]
    J = [0] + [j for j in range(2, 4*t+3) if j != jp]
    S = [s for s in list(range(3, 4*t+8, 2)) + list(range(4*t+8, 8*t+5, 2)) if s != 6*t+3+jp]
    return I, J, S
def solve(t, jp, secs=20, fix=(), extra=None, step2=True):
    I, J, S = data(t, jp)
    if len(S) != len(I): return None
    md = cp_model.CpModel(); Ss = set(S)
    x = {(i, j): md.NewBoolVar("") for i in I for j in J if i+j in Ss}
    for i in I: md.AddExactlyOne(x[i, j] for j in J if (i, j) in x)
    for j in J: md.AddExactlyOne(x[i, j] for i in I if (i, j) in x)
    for s in S: md.AddExactlyOne(x[i, s-i] for i in I if (i, s-i) in x)
    for e in fix: md.Add(x[e] == 1)
    if extra: extra(md, x)
    reg = []
    for (i, j) in x:
        for d, w in ((1, 2), (2, 1)) if step2 else ((1, 1),):
            if (i+d, j+d) in x:
                b = md.NewBoolVar(""); md.AddImplication(b, x[i, j]); md.AddImplication(b, x[i+d, j+d]); reg.append(w*b)
    md.Maximize(sum(reg))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 8
    st = s.Solve(md)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None
    return s.StatusName(st), sorted(e for e in x if s.Value(x[e]))
def diag(P, t):
    by = {}
    for i, j in P: by.setdefault(j-i, []).append(i)
    out = []
    for d, ii in sorted(by.items()):
        ii.sort(); a = 0
        while a < len(ii):
            b = a; st = None
            while b+1 < len(ii) and ii[b+1]-ii[b] in (1, 2) and (st is None or ii[b+1]-ii[b] == st): st = ii[b+1]-ii[b]; b += 1
            out.append((ii[a], ii[b], st or 1, d)); a = b+1
    return sorted(out)
def r4(x, t):
    # relative to t: show as a*t+b with a chosen near
    for a in (0, 2, 4, 6, 8):
        if abs(x - a*t) <= t: return '%dt%+d' % (a, x - a*t) if a else '%d' % x
    return str(x)
if __name__ == "__main__":
    jp_expr = sys.argv[1]
    for t in map(int, sys.argv[2:]):
        jp = eval(jp_expr)
        r = solve(t, jp)
        if r is None: print('t=%d jp=%d none' % (t, jp)); continue
        print('t=%d jp=%d %s blocks=%d' % (t, jp, r[0], len(diag(r[1], t))))
        for a, b, st, d in diag(r[1], t):
            print('   i [%s..%s]/%d d=j-i=%d  sums %d..%d' % (r4(a, t), r4(b, t), st, d, 2*a+d, 2*b+d))
