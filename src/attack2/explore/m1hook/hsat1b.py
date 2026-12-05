# Same condition as hsat1.py, objective = minimise number of blocks.  A pair (h,c) of a pairing continues
# a block if (h-1,c+1) or (h-1,c-1) is a pair of the same pairing on the same side (c>h vs c<h).
import sys
from ortools.sat.python import cp_model
from hsat1 import solve as _s
def solve(J, secs, extra=None, hint=None):
    md = cp_model.CpModel()
    L = list(range(1, 2*J)) + [2*J+1]
    E = [J] + list(range(J+2, 2*J+1)); D = list(range(1, J)) + [J+1]
    inH = {c: md.NewBoolVar("") for c in L}
    md.Add(sum(inH.values()) == J)
    y = {(h, e): md.NewBoolVar("") for h in L for e in E if (e-h) in D}
    for h in L: md.Add(sum(v for (a, e), v in y.items() if a == h) == inH[h])
    for e in E: md.AddExactlyOne([v for (a, b), v in y.items() if b == e])
    for d in D: md.AddExactlyOne([v for (a, b), v in y.items() if b-a == d])
    x = {(h, f): md.NewBoolVar("") for h in L for f in L if 1 <= abs(h-f) <= J}
    for c in L:
        md.Add(sum(v for (a, b), v in x.items() if b == c) == 1 - inH[c])
        md.Add(sum(v for (a, b), v in x.items() if a == c) == inH[c])
    for d in range(1, J+1): md.AddExactlyOne([v for (a, b), v in x.items() if abs(a-b) == d])
    if extra: extra(md, J, inH, x, y)
    starts = []
    for X in (x, y):
        for (h, c), v in X.items():
            nb = [X[q] for q in [(h-1, c+1), (h-1, c-1)] if q in X and (q[1] > q[0]) == (c > h)]
            s = md.NewBoolVar(""); starts.append(s); md.AddBoolOr(nb + [s, v.Not()])
    md.Minimize(sum(starts))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 4
    r = s.Solve(md)
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return ("none" if r == cp_model.INFEASIBLE else "unknown")
    H = [c for c in L if s.Value(inH[c])]
    return H, sorted(k for k, v in x.items() if s.Value(v)), sorted(k for k, v in y.items() if s.Value(v)), s.ObjectiveValue(), r == cp_model.OPTIMAL
def fmt(P):
    out = []; P = sorted(P); used = set()
    for p in P:
        if p in used: continue
        blk = [p]; used.add(p)
        while True:
            h, c = blk[-1]; nxt = [q for q in [(h+1, c-1), (h+1, c+1)] if q in P and q not in used and (q[1] > q[0]) == (c > h)]
            if not nxt: break
            blk.append(nxt[0]); used.add(nxt[0])
        out.append(f"[{blk[0][0]}..{blk[-1][0]}]->[{blk[0][1]}..{blk[-1][1]}]" if len(blk) > 1 else f"{p[0]}->{p[1]}")
    return " ".join(out)
if __name__ == "__main__":
    secs = float(sys.argv[1])
    for J in map(int, sys.argv[2:]):
        res = solve(J, secs)
        if isinstance(res, str): print(J, res, flush=True); continue
        H, P, Q, obj, opt = res
        print(f"J={J} blocks={obj} opt={opt} H={H}")
        print("  slots: ", fmt(Q)); print("  leaves:", fmt(P), flush=True)
