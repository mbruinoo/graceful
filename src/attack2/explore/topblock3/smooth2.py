"""Top blocks maximising arithmetic regularity: a leg v->x (sign s) is 'continued' if
v+d -> x+e with the same sign for some d in {1,2}, e in {-2,-1,1,2} (inner step != 0).
Each leg counted once.  Prints the graph grouped into maximal arithmetic runs."""
import sys
from ortools.sat.python import cp_model
sys.path.insert(0, "../topblock2")
from check import check

STEPS = [(d, e) for d in (1, 2) for e in (-2, -1, 1, 2)]

def solve(m, k, time=60, workers=8, extra=None):
    lo, hi = m+1, m+2*k
    M = cp_model.CpModel(); E = {}   # (v, x, sgn) -> var
    for v in range(lo, hi+1):
        for x in range(lo, hi+1):
            for sg in '+-':
                u = v + x if sg == '+' else v - x
                if not (lo <= u <= hi) or u == v or u == x and False: continue
                if sg == '-' and not (2*x < v): continue
                if u == x: continue
                E[v, x, sg] = M.NewBoolVar("")
    outer = {z: M.NewBoolVar("") for z in range(lo, hi+1)}
    asout = {z: [] for z in range(lo, hi+1)}; astgt = {z: [] for z in range(lo, hi+1)}; asinn = {z: [] for z in range(lo, hi+1)}
    for (v, x, sg), var in E.items():
        u = v + x if sg == '+' else v - x
        asout[v].append(var); astgt[x].append(var); asinn[u].append(var)
    for z in range(lo, hi+1):
        M.Add(sum(asout[z]) == outer[z]); M.Add(sum(astgt[z]) == outer[z])
        M.Add(sum(asinn[z]) == 1 - outer[z])
    zs = []
    for (v, x, sg), var in E.items():
        cs = []
        for d, e in STEPS:
            du = d + e if sg == '+' else d - e
            if du == 0: continue
            w = E.get((v+d, x+e, sg))
            if w is None: continue
            z = M.NewBoolVar(""); M.AddImplication(z, var); M.AddImplication(z, w); cs.append(z)
        if cs:
            M.AddAtMostOne(cs); zs += cs
    if extra: extra(M, E, outer)
    M.Maximize(sum(zs))
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = time; S.parameters.num_workers = workers
    r = S.Solve(M)
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None
    legs = [(v, x, sg) for (v, x, sg), var in E.items() if S.Value(var)]
    return legs, int(S.ObjectiveValue())

def runs(legs):
    """greedy decomposition into arithmetic runs (d,e) along increasing v"""
    D = {v: (x, sg) for v, x, sg in legs}; used = set(); out = []
    for v in sorted(D):
        if v in used: continue
        x, sg = D[v]; best = [(v, x)]
        for d, e in STEPS:
            seq = [(v, x)]
            while True:
                vv, xx = seq[-1][0] + d, seq[-1][1] + e
                if vv in D and vv not in used and D[vv] == (xx, sg): seq.append((vv, xx))
                else: break
            if len(seq) > len(best): best = seq; bd = (d, e)
        for vv, _ in best: used.add(vv)
        if len(best) == 1: out.append(f"{v}->{x}{sg}")
        else: out.append(f"[{best[0][0]}..{best[-1][0]}:{bd[0]}]->[{best[0][1]}..{best[-1][1]}:{bd[1]}]{sg}")
    return out

if __name__ == "__main__":
    m, k = int(sys.argv[1]), int(sys.argv[2]); tm = int(sys.argv[3]) if len(sys.argv) > 3 else 60
    legs, val = solve(m, k, tm)
    L = [(v + x if sg == '+' else v - x, v) for v, x, sg in legs]
    assert check(m, k, L) is True
    rr = runs(legs)
    print(f"m={m} k={k} reg={val} nruns={len(rr)}:", "  ".join(rr))
