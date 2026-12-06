# py_plan.py -- J = 8k, k = 0 mod 4.  Left-end set P_y = [0,4k-1] u ([6k,8k-1] \ {13k/2}) u {17k/2, 10k-1} u [12k,14k-2].
# Skolem pieces fixed by hand (A', P0-lower reflection, three singles); the rest of the Skolem by the Boolean model.
# Also checks that a pairing of the H2-down hubs with leaves [8k,10k-3] \ {17k/2} u {13k/2} exists (CP-SAT).
import sys
from ortools.sat.python import cp_model


def Py(k):
    return sorted(set(range(4 * k)) | (set(range(6 * k, 8 * k)) - {13 * k // 2}) | {17 * k // 2, 10 * k - 1} | set(range(12 * k, 14 * k - 1)))


def fixedS(k, level):
    S = {}
    if level >= 1:
        for i in range(1, 2 * k - 1):          # A': (14k-2-i, 14k-2+i), evens 2..4k-4
            S[2 * i] = 14 * k - 2 - i
        for j in range(2 * k):                 # (2k-1-j, 4k+j), odds 2k+1..6k-1
            S[2 * k + 1 + 2 * j] = 2 * k - 1 - j
        S[2 * k - 1] = 14 * k - 2              # 14k-2 -> 16k-3
        S[6 * k] = 10 * k - 1                  # 10k-1 -> 16k-1
        S[15 * k // 2 - 2] = 17 * k // 2       # 17k/2 -> 16k-2
    return S


def skolem(k, t, level, extra=None):
    J = 8 * k; P = set(Py(k)); R = set(range(2 * J)) - P
    S = fixedS(k, level)
    for d, x in S.items():
        assert x in P and x + d in R, (d, x)
    assert len(set(S.values())) == len(S) and len({x + d for d, x in S.items()}) == len(S)
    m = cp_model.CpModel(); X = {}
    for d in range(1, J + 1):
        for x in P:
            if x + d in R and (d not in S or S[d] == x):
                X[d, x] = m.NewBoolVar("")
    for d in range(1, J + 1):
        m.AddExactlyOne([v for (dd, x), v in X.items() if dd == d])
    for x in P:
        m.AddExactlyOne([v for (dd, xx), v in X.items() if xx == x])
    for r in R:
        m.AddExactlyOne([v for (dd, xx), v in X.items() if xx + dd == r])
    if extra:
        extra(m, X, k)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = t; s.parameters.num_workers = 4
    st = s.Solve(m)
    sol = {d: x for (d, x), v in X.items() if st in (2, 4) and s.Value(v)}
    return s.StatusName(st), sol


if __name__ == "__main__":
    t = float(sys.argv[1]); level = int(sys.argv[2])
    for k in map(int, sys.argv[3:]):
        st, sol = skolem(k, t, level)
        print(k, st, flush=True)
        if sol and len(sys.argv) > 0:
            S = fixedS(k, level)
            free = sorted((d, x, x + d) for d, x in sol.items() if d not in S)
            print("  free:", free)
