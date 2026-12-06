# Mirrored upper problem for k odd under the lower part A:[k+1,(3k+3)/2] c=2k, C:[(3k+5)/2,2k-2] c=2k-1,
# y=(5k-5)/2 -> (k-5)/2, x=2k-1 up.  (i,j) coords: hub 3k+1-i, leaf 3k+1+j, length i+j.
import sys
from ortools.sat.python import cp_model
def data(k):
    I = [i for i in range(1, k-3) if i != (k+7)//2] + [k-2, k, k+2]
    need = {i: 1 for i in I}; need[k] = 2
    J = [0] + list(range(2, k))
    S = list(range(3, k+5, 2)) + list(range(k+5, 2*k-1, 2))
    return need, J, S
def solve(k, secs, fix=()):
    need, J, S = data(k)
    md = cp_model.CpModel()
    x = {(i, j): md.NewBoolVar("") for i in need for j in J if i+j in S}
    for i in need: md.Add(sum(v for (a, b), v in x.items() if a == i) == need[i])
    for j in J: md.AddExactlyOne(v for (a, b), v in x.items() if b == j)
    for s in S: md.AddExactlyOne(v for (a, b), v in x.items() if a+b == s)
    for e in fix: md.Add(x[e] == 1)
    reg = []
    for (i, j) in x:
        if (i+2, j+2) in x:
            b = md.NewBoolVar(""); md.AddImplication(b, x[i, j]); md.AddImplication(b, x[i+2, j+2]); reg.append(b)
    md.Maximize(sum(reg))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 4
    st = s.Solve(md)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None
    return s.StatusName(st), sorted(e for e, v in x.items() if s.Value(v))
def show(P):
    used = set()
    for e in P:
        if e in used: continue
        run = [e]
        while (run[-1][0]+2, run[-1][1]+2) in P: run.append((run[-1][0]+2, run[-1][1]+2))
        used.update(run)
        print('   i %d..%d  j %d..%d (i-j=%d) sums %d..%d' % (run[0][0], run[-1][0], run[0][1], run[-1][1], e[0]-e[1], sum(run[0]), sum(run[-1])))
if __name__ == "__main__":
    for k in map(int, sys.argv[2:]):
        r = solve(k, float(sys.argv[1])); print('k=%d' % k, r[0] if r else None)
        if r: show(r[1])
        sys.stdout.flush()
