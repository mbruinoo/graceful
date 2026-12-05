# Even J = 4r+2, k = 2r+1.  Low part fixed as in the odd family (s -> r), X: k+r+2 -> 3k+r+2 (length 2k).
# High region cells C = [2k+2, 4k-1] u {4k+1} minus {3k+r+2}: choose hubs/leaves and pairs with lengths
# evens [k+1, 2k-2], odds [1, k-2]; min blocks.  Report hub-sum condition.
import sys
from ortools.sat.python import cp_model
from leafmin import fmtl
def low(J):
    k = J//2; r = (k-1)//2; P = {}
    P[k] = k+2; P[k+1] = 1
    for j in range(1, r): P[k+2+j] = k-j
    P[k+r+2] = 3*k+r+2
    for j in range(1, r+1): P[k+r+2+j] = k-r+1-j
    return P
def run(J, secs, sumcond=True):
    k = J//2; r = (k-1)//2; P = low(J)
    C = [c for c in list(range(2*k+2, 4*k)) + [4*k+1] if c != 3*k+r+2]
    Ls = [l for l in range(k+1, 2*k-1) if l % 2 == 0] + [l for l in range(1, k-1) if l % 2]
    md = cp_model.CpModel()
    inH = {c: md.NewBoolVar("") for c in C}
    x = {(h, f): md.NewBoolVar("") for h in C for f in C if abs(h-f) in Ls}
    for c in C:
        md.Add(sum(v for (a, b), v in x.items() if a == c) == inH[c])
        md.Add(sum(v for (a, b), v in x.items() if b == c) == 1 - inH[c])
    for l in Ls: md.AddExactlyOne([v for (a, b), v in x.items() if abs(a-b) == l])
    if sumcond: md.Add(sum(c*inH[c] for c in C) + sum(P) == J*J-2)
    st = []
    for (h, c), v in x.items():
        nb = [x[q] for q in [(h-1, c+1), (h-1, c-1)] if q in x and (q[1] > q[0]) == (c > h)]
        z = md.NewBoolVar(""); st.append(z); md.AddBoolOr(nb + [z, v.Not()])
    md.Minimize(sum(st))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = secs; s.parameters.num_workers = 4
    res = s.Solve(md)
    if res not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return "none" if res == cp_model.INFEASIBLE else "unknown"
    Q = sorted(k_ for k_, v in x.items() if s.Value(v))
    return f"blocks={s.ObjectiveValue()} opt={res == cp_model.OPTIMAL} hubsum_ok: " + fmtl(Q)
if __name__ == "__main__":
    secs = float(sys.argv[1])
    for J in map(int, sys.argv[2:]): print(f"J={J} k={J//2}", run(J, secs), flush=True)
