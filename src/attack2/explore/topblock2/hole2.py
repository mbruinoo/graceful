"""Like hole.py but the self-tiling sub-block of anchors may sit anywhere:
anchors [a+s, a+s+P'-1] tile a contiguous interval H by themselves; the remaining
anchors form one cycle (ascending order) and tile [1,3P] minus H."""
import sys
from ortools.sat.python import cp_model
def search(a, P, s, Pp, time=5):
    N = 3*P; A = [p for p in range(a, a+P) if not (a+s <= p < a+s+Pp)]; q = len(A)
    pi = {A[i]: A[(i+1) % q] for i in range(q)}
    Mo = cp_model.CpModel(); cover = {v: [] for v in range(1, N+1)}; hs = {}
    for h0 in range(1, N - 3*Pp + 2):
        v = Mo.NewBoolVar(""); hs[h0] = v
        for c in range(h0, h0+3*Pp): cover[c].append(v)
    Mo.AddExactlyOne(list(hs.values()))
    for p in A:
        t_s = pi[p]; L = []
        for t in "+-":
            if t == '+' and t_s == p: continue
            sh = [0, p, t_s] if t == '+' else [-t_s, 0, p]
            for y in range(1 - min(sh), N - max(sh) + 1):
                v = Mo.NewBoolVar(""); L.append(v)
                for c in sh: cover[y+c].append(v)
        if not L: return False
        Mo.AddExactlyOne(L)
    for c, vs in cover.items(): Mo.AddExactlyOne(vs)
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = time; S.parameters.num_workers = 8
    return S.Solve(Mo) in (cp_model.OPTIMAL, cp_model.FEASIBLE)
if __name__ == "__main__":
    for a in range(int(sys.argv[1]), int(sys.argv[2])+1):
        for P in range(a+1, 3*a):
            res = [(s, Pp) for s in range(0, P) for Pp in range(max(1, (a+s)//2), P - s + 1) if Pp < P and search(a, P, s, Pp, 3)]
            print(a, P, res[:8]); sys.stdout.flush()
