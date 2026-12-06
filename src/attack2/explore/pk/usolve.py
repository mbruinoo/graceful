# usolve.py -- mirrored upper problem U'(k), option Y, in (i,j) coords: i in [1,k-2]-{k/2+2} + {k,k},
# j in {0}+[2,k-1], sums odd {1}+[5,k+1] and even [k+2,2k-2].  Maximise diagonal adjacencies (step 1 or 2).
import sys
from ortools.sat.python import cp_model
def solve(k, secs, step2=True, fix=()):
    m = k//2
    I = [i for i in range(1, k-1) if i != m+2] + [k]
    need = {i: 1 for i in I}; need[k] = 2
    J = [0] + list(range(2, k))
    S = [1] + list(range(5, k+2, 2)) + list(range(k+2, 2*k-1, 2))
    md = cp_model.CpModel()
    x = {(i, j): md.NewBoolVar("") for i in I for j in J if i+j in S}
    for i in I: md.Add(sum(v for (a, b), v in x.items() if a == i) == need[i])
    for j in J: md.AddExactlyOne(v for (a, b), v in x.items() if b == j)
    for s in S: md.AddExactlyOne(v for (a, b), v in x.items() if a+b == s)
    for e in fix: md.Add(x[e] == 1)
    reg = []
    for (i, j) in x:
        for d in ((2,) if step2 else (1,)):
            if (i+d, j+d) in x:
                b = md.NewBoolVar(""); md.AddImplication(b, x[i, j]); md.AddImplication(b, x[i+d, j+d]); reg.append(b)
    md.Maximize(sum(reg))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 4
    st = s.Solve(md)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None
    return s.StatusName(st), sorted(e for e, v in x.items() if s.Value(v))
if __name__ == "__main__":
    secs = float(sys.argv[1]); st2 = sys.argv[2] == '2'
    for k in map(int, sys.argv[3:]):
        r = solve(k, secs, st2); m = k//2
        print('k=%d m=%d' % (k, m), r[0] if r else None)
        if r:
            P = r[1]; used = set()
            for e in P:
                if e in used: continue
                d = None
                for dd in ((2,) if st2 else (1,)):
                    if (e[0]+dd, e[1]+dd) in P and dd not in (None,): d = dd; break
                run = [e]
                if d:
                    while (run[-1][0]+d, run[-1][1]+d) in P: run.append((run[-1][0]+d, run[-1][1]+d))
                used.update(run)
                print('   i %s..%s  j %s..%s  step %s  sums %d..%d' % (run[0][0], run[-1][0], run[0][1], run[-1][1], d, sum(run[0]), sum(run[-1])))
        sys.stdout.flush()
