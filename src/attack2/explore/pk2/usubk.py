# usubk.py -- upper subproblem of the one-swap design for odd k (lower: [k+1,p-1]->2k, [p+1,2k-1]->2k+1, p=(3k+5)/2 up to 3k+1+jp, 2k+1 -> 1)
import sys
from ortools.sat.python import cp_model
from usub import diag
def data(k, jp):
    I = list(range(1, k-3)) + [k-2, k]
    J = [0] + [j for j in range(2, k) if j != jp]
    Lp = (3*k-3)//2 + jp
    S = [s for s in list(range(3, k+5, 2)) + list(range(k+5, 2*k-1, 2)) if s != Lp]
    return I, J, S
def solve(k, jp, secs=20, fix=(), workers=4):
    I, J, S = data(k, jp)
    if len(S) != len(I): return None
    md = cp_model.CpModel(); Ss = set(S)
    x = {(i, j): md.NewBoolVar("") for i in I for j in J if i+j in Ss}
    for i in I: md.AddExactlyOne(x[i, j] for j in J if (i, j) in x)
    for j in J: md.AddExactlyOne(x[i, j] for i in I if (i, j) in x)
    for s in S: md.AddExactlyOne(x[i, s-i] for i in I if (i, s-i) in x)
    for e in fix: md.Add(x[e] == 1)
    reg = []
    for (i, j) in x:
        for d, w in ((1, 2), (2, 1)):
            if (i+d, j+d) in x:
                b = md.NewBoolVar(""); md.AddImplication(b, x[i, j]); md.AddImplication(b, x[i+d, j+d]); reg.append(w*b)
    md.Maximize(sum(reg))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = workers
    st = s.Solve(md)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None
    return s.StatusName(st), sorted(e for e in x if s.Value(x[e]))
def rk(x, k):
    best = min((abs(x - a*k/4), a) for a in range(0, 9))
    a = best[1]
    if a == 0: return str(x)
    return '(%dk%+d)/4' % (a, 4*x - a*k) if (a*k) % 4 else '%dk/4%+d' % (a, x - a*k//4)
if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == 'scan':
        for k in map(int, sys.argv[2:]):
            ok = []
            for jp in [0] + list(range(2, k)):
                r = solve(k, jp, secs=5)
                if r: ok.append((jp, len(diag(r[1], 0))))
            print(k, ok, flush=True)
    else:
        for k in map(int, sys.argv[2:]):
            jp = eval(mode)
            r = solve(k, jp, secs=40)
            if r is None: print('k=%d jp=%d none' % (k, jp)); continue
            print('k=%d jp=%d %s blocks=%d' % (k, jp, r[0], len(diag(r[1], 0))))
            for a, b, st, d in diag(r[1], 0):
                print('   i [%s..%s]/%d d=%d  j %s..%s sums %d..%d' % (rk(a, k), rk(b, k), st, d, rk(a+d,k), rk(b+d,k), 2*a+d, 2*b+d), flush=True)
