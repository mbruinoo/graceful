# leaf pairing for the hb.py sets, maximizing regular neighbour pairs (h,f),(h+2,f+d), d in DS
import sys
from ortools.sat.python import cp_model
from hb import sets
def run(J, secs, DS=(-2, 4), extra=None, quiet=False):
    B2, H = sets(J, 'b'); H = sorted(H)
    F = sorted(set(range(1, 4*J+1)) - B2 - set(H))
    md = cp_model.CpModel()
    x = {(h, f): md.NewBoolVar("") for h in H for f in F if 1 <= abs(h-f) <= 2*J}
    for h in H: md.Add(sum(x[h, f] for f in F if (h, f) in x) == 2)
    for f in F: md.AddExactlyOne(x[h, f] for h in H if (h, f) in x)
    for l in range(1, 2*J+1): md.AddExactlyOne(x[kk] for kk in x if abs(kk[0]-kk[1]) == l)
    reg = []
    for (h, f) in x:
        for d in DS:
            if (h+2, f+d) in x:
                b = md.NewBoolVar(""); md.AddImplication(b, x[h, f]); md.AddImplication(b, x[h+2, f+d]); reg.append(b)
    if extra: extra(md, x, J)
    md.Maximize(sum(reg))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 4
    st = s.Solve(md)
    print(J, s.StatusName(st), s.ObjectiveValue(), s.BestObjectiveBound(), flush=True)
    out = {}
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        for h in H:
            fs = sorted(f for f in F if (h, f) in x and s.Value(x[h, f])); out[h] = fs
            if not quiet: print('   hub %3d (h-2J=%4d) -> %s  len %s' % (h, h-2*J, fs, [f-h for f in fs]))
    return out
if __name__ == "__main__":
    secs = float(sys.argv[1])
    for J in map(int, sys.argv[2:]): run(J, secs)
