# Head problem (even case, r even): i in {0,1} u [3,r], j in [1,r-1] u {r+1}, sums i+j = {2,4,..,2r-2} u {2r-1}.
# Minimise number of pairs (i,j) that do not continue (i-p, j-p) for some p in STRIDES.
import sys
from ortools.sat.python import cp_model
def run(r, strides, secs, I=None, Jset=None, S=None):
    I = I or ([0, 1] + list(range(3, r+1))); Jset = Jset or (list(range(1, r)) + [r+1])
    S = S or (list(range(2, 2*r-1, 2)) + [2*r-1])
    md = cp_model.CpModel()
    x = {(i, j): md.NewBoolVar("") for i in I for j in Jset if i+j in S}
    for i in I: md.AddExactlyOne([v for (a, b), v in x.items() if a == i])
    for j in Jset: md.AddExactlyOne([v for (a, b), v in x.items() if b == j])
    for s in S: md.AddExactlyOne([v for (a, b), v in x.items() if a+b == s])
    st = []
    for (i, j), v in x.items():
        nb = [x[(i-p, j-p)] for p in strides if (i-p, j-p) in x]
        z = md.NewBoolVar(""); st.append(z); md.AddBoolOr(nb + [z, v.Not()])
    md.Minimize(sum(st))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 4
    res = s.Solve(md)
    if res not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None
    return s.ObjectiveValue(), res == cp_model.OPTIMAL, sorted(k for k, v in x.items() if s.Value(v))
if __name__ == "__main__":
    secs = float(sys.argv[1]); strides = [int(p) for p in sys.argv[2].split(",")]
    for r in map(int, sys.argv[3:]):
        out = run(r, strides, secs)
        if out is None: print(r, "none"); continue
        ob, opt, P = out
        print(f"r={r} starts={ob} opt={opt}:", " ".join(f"{i}:{j}" for i, j in P), flush=True)
