"""KIND P (top, slide S*) or Pp (low, slide S). One-sided patch problem P(J) for the slide S* (top end of the S-slide construction):
bijection pi: [1,J] -> [1,J-r] u [J-r+Q+1, J+Q]  with sums = W u {2y : Q+1 <= y <= J},
W = odd low window {2Q+1+2e, ..., 4Q-1+2e}.  Fewest translation pieces."""
import sys
from ortools.sat.python import cp_model
from minpieces import pieces

KIND = 'P'
def pj_sets(Q, e, J):
    r = 2*Q - 1 + 2*e
    if KIND == 'P': img = list(range(1, J-r+1)) + list(range(J-r+Q+1, J+Q+1))
    else: img = list(range(1, J-Q+1)) + list(range(J+1+r-Q, J+r+1))
    T = set(range(2*Q+1+2*e, 4*Q+2*e, 2)) | set(range(2*Q+2, 2*J+1, 2))
    return img, T

def solve(Q, e, J, tl=30):
    img, T = pj_sets(Q, e, J)
    M = cp_model.CpModel(); x = {}
    for i in range(1, J+1):
        for j in img:
            if i + j in T: x[i, j] = M.NewBoolVar("")
    for i in range(1, J+1): M.AddExactlyOne([x[i, j] for j in img if (i, j) in x])
    for j in img: M.AddExactlyOne([x[i, j] for i in range(1, J+1) if (i, j) in x])
    for v in T: M.AddExactlyOne([b for (i, j), b in x.items() if i + j == v])
    same = []
    for i in range(1, J):
        s = M.NewBoolVar(""); prs = []
        for j in img:
            if (i, j) in x and (i+1, j+1) in x:
                p = M.NewBoolVar(""); M.AddImplication(p, x[i, j]); M.AddImplication(p, x[i+1, j+1]); prs.append(p)
        M.Add(sum(prs) >= s); same.append(s)
    M.Maximize(sum(same))
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = tl; S.parameters.num_workers = 2
    res = S.Solve(M)
    if res not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None, res
    return {i: j for (i, j), b in x.items() if S.Value(b)}, res

if __name__ == "__main__":
    KIND = sys.argv[1]; e = int(sys.argv[2]); J0 = int(sys.argv[3])
    for Q in map(int, sys.argv[4:]):
        r = 2*Q-1+2*e; p = Q + r
        for J in (range(J0 if J0 > 0 else Q+1, (J0 if J0 > 0 else Q+1)+p) if J0 >= 0 else range(4*Q, 5*Q-1)):
            sig, res = solve(Q, e, J)
            if sig is None: print(Q, e, J, J-r-1, "NONE", res, flush=True); continue
            P = pieces(sig)
            print(Q, e, J, J-r-1, len(P), ' '.join(f"[{a},{b}]{d:+d}" for a, b, d in P), flush=True)
