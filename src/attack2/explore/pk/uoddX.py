# k = 1 mod 4, option X': lower = diagonal i=j (j != (k+5)/2) + (k+1, (k+5)/2).  Upper (i,j) problem:
# i in [1,k-4] + {k-2, k, (3k-3)/2}, j in {0}+[2,k-1], sums odd [3,2k-3] - {(3k+7)/2} + {k+5, 2k}.
import sys
from ortools.sat.python import cp_model
import uodd
def solve(k, secs):
    I = list(range(1, k-3)) + [k-2, k, (3*k-3)//2]
    J = [0] + list(range(2, k))
    S = [s for s in range(3, 2*k-2, 2) if s != (3*k+7)//2] + [k+5, 2*k]
    md = cp_model.CpModel()
    x = {(i, j): md.NewBoolVar("") for i in I for j in J if i+j in S}
    for i in I: md.AddExactlyOne(v for (a, b), v in x.items() if a == i)
    for j in J: md.AddExactlyOne(v for (a, b), v in x.items() if b == j)
    for s in S: md.AddExactlyOne(v for (a, b), v in x.items() if a+b == s)
    reg = []
    for (i, j) in x:
        for d, w in ((2, 1), (1, 1)):
            if (i+d, j+d) in x:
                b = md.NewBoolVar(""); md.AddImplication(b, x[i, j]); md.AddImplication(b, x[i+d, j+d]); reg.append(w*b)
    md.Maximize(sum(reg))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 4
    st = s.Solve(md)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None
    return s.StatusName(st), sorted(e for e, v in x.items() if s.Value(v))
def show(P):
    S = set(P); used = set()
    for e in sorted(P):
        if e in used: continue
        best = [e]
        for d in (1, 2):
            run = [e]
            while (run[-1][0]+d, run[-1][1]+d) in S and (run[-1][0]+d, run[-1][1]+d) not in used: run.append((run[-1][0]+d, run[-1][1]+d))
            if len(run) > len(best): best = run
        used.update(best)
        print('   i %d..%d  j %d..%d (i-j=%d) sums %d..%d' % (best[0][0], best[-1][0], best[0][1], best[-1][1], e[0]-e[1], sum(best[0]), sum(best[-1])))
def main():
    for k in map(int, sys.argv[2:]):
        r = solve(k, float(sys.argv[1])); print('k=%d' % k, r[0] if r else None)
        if r: show(r[1])
        sys.stdout.flush()
if __name__ == "__main__": main()
