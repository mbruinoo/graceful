# Given H (J = 2 mod 4, hooked), find slot matching and leaf matching separately, minimising the number of
# blocks (a pair (h,c) starts a block unless (h-1,c+1) or (h-1,c-1) is also a pair of the same matching
# with the same side).
import sys
from ortools.sat.python import cp_model
def run(J, H, which, secs):
    md = cp_model.CpModel(); N = 2*J; C = range(1, N+1)
    if which == "slot":
        X = {(h, t): md.NewBoolVar("") for h in H for t in range(J+1, N+1) if 1 <= t-h <= J}
        for h in H: md.AddExactlyOne([X[h, t] for t in range(J+1, N+1) if (h, t) in X])
        for t in range(J+1, N+1): md.AddExactlyOne([X[h, t] for h in H if (h, t) in X])
        md.Add(X[J, J+1] == 1); md.Add(X[J+1, 2*J] == 1)
    else:
        O = [c for c in C if c not in H]
        X = {(h, c): md.NewBoolVar("") for h in H for c in O if 1 <= abs(h-c) <= J and h != J}
        for c in O: md.AddExactlyOne([X[h, c] for h in H if (h, c) in X])
        for h in H:
            if h == J: continue
            md.Add(sum(X[h, c] for c in O if (h, c) in X) == (2 if h == J+1 else 1))
    for d in range(1, J+1): md.AddExactlyOne([v for (h, c), v in X.items() if abs(h-c) == d])
    starts = []
    for (h, c), v in X.items():
        nb = [X[q] for q in [(h-1, c+1), (h-1, c-1)] if q in X and (q[1] > q[0]) == (c > h)]
        s = md.NewBoolVar(""); starts.append(s)
        md.AddBoolOr(nb + [s, v.Not()])
    md.Minimize(sum(starts))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 4
    r = s.Solve(md)
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None
    return sorted(k for k, v in X.items() if s.Value(v)), s.ObjectiveValue(), r == cp_model.OPTIMAL
def fmt(P):
    # group into blocks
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
    which = sys.argv[1]; secs = float(sys.argv[2])
    for J in map(int, sys.argv[3:]):
        k = J//2; H = sorted(set(range(k+1, 3*k+1)) - {2*k-1} | {k-1})
        res = run(J, H, which, secs)
        print(J, "k=%d" % k, which, "none" if not res else f"blocks={res[1]} opt={res[2]}: {fmt(res[0])}", flush=True)
