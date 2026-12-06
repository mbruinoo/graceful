"""TP with free permutation: anchors [a, a+P-1]; choose a permutation pi (no fixed
points for '+'), a type and a translation for each anchor's triomino, tiling [1,3P]."""
import sys
from ortools.sat.python import cp_model
def tpgen(a, P, time=20):
    A = list(range(a, a+P)); N = 3*P
    Mo = cp_model.CpModel(); cover = {v: [] for v in range(1, N+1)}
    insucc = {s: [] for s in A}; choice = {}
    for p in A:
        L = []
        for s in A:
            for t in "+-":
                if t == '+' and s == p: continue
                sh = [0, p, s] if t == '+' else [-s, 0, p]
                for y in range(1 - min(sh), N - max(sh) + 1):
                    v = Mo.NewBoolVar(""); L.append(v); insucc[s].append(v); choice[v] = (p, s, t, y)
                    for c in sh: cover[y+c].append(v)
        Mo.AddExactlyOne(L)
    for s in A: Mo.AddExactlyOne(insucc[s])
    for c, vs in cover.items(): Mo.AddExactlyOne(vs)
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = time; S.parameters.num_workers = 8
    r = S.Solve(Mo)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return sorted(choice[v] for v in choice if S.Value(v))
    return None if r == cp_model.INFEASIBLE else "unknown"
if __name__ == "__main__":
    for a in range(int(sys.argv[1]), int(sys.argv[2])+1):
        row = ""
        for P in range(max(1, a//3), a+2):
            r = tpgen(a, P, 20)
            row += f" {P}:" + ("." if r is None else "?" if r == "unknown" else "Y")
        print(a, row); sys.stdout.flush()
