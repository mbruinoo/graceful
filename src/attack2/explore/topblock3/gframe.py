"""Generalised frame GF(m,t,P): P subset of [1,2m+1], |P| = t.
  B = [m+1, m+t], W = [w0+1, w0+2m+1] with w0 = 3m+1+t, E = w0 + P,
  core C = [m+t+1, 3m+1] (n = 2m+1-t), D = [3m+2, 3m+1+t], T = [5m+3+t, 5m+2+2t].
  G1: bijection f:[1,t]->P with {i + f(i)} = [m+2, m+1+t]      (legs m+i -> w0+f(i), sum)
  G2: bijection g:P->[1,t] with {e - g(e)} = [m+1-t, m] and 2g(e) < m+1+t+e  (legs w0+e -> m+g(e), difference)
  G3: permutation sigma of [1,n] with {i+sigma(i)} = (m+1-t) + ([1,2m+1] - P)  (legs m+t+i -> m+t+sigma(i))
"""
import sys
from ortools.sat.python import cp_model

def match(A, Bs, op, target, time=20, allow=lambda a, b: True):
    M = cp_model.CpModel(); x = {}
    for a in A:
        for b in Bs:
            v = op(a, b)
            if v in target and allow(a, b): x[a, b] = M.NewBoolVar("")
    for a in A: M.AddExactlyOne([v for (p, q), v in x.items() if p == a])
    for b in Bs: M.AddExactlyOne([v for (p, q), v in x.items() if q == b])
    for s in target: M.AddExactlyOne([v for (p, q), v in x.items() if op(p, q) == s])
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = time; S.parameters.num_workers = 4
    r = S.Solve(M)
    if r not in (cp_model.OPTIMAL, cp_model.FEASIBLE): return None if r == cp_model.INFEASIBLE else "?"
    return {p: q for (p, q), v in x.items() if S.Value(v)}

def g1(m, t, P): return match(list(range(1, t+1)), sorted(P), lambda i, e: i + e, set(range(m+2, m+2+t)))
def g2(m, t, P):
    # order condition of the difference leg: 2(m+j) < w0+e, i.e. 2j < m+1+t+e
    return match(sorted(P), list(range(1, t+1)), lambda e, j: e - j, set(range(m+1-t, m+1)),
                 allow=lambda e, j: 2*j < m + 1 + t + e)
def g3(m, t, P):
    n = 2*m + 1 - t
    if n == 0: return {}
    tgt = set(m+1-t+w for w in range(1, 2*m+2) if w not in P)
    return match(list(range(1, n+1)), list(range(1, n+1)), lambda i, j: i + j, tgt)

def legs(m, t, P, f, g, sig):
    w0 = 3*m + 1 + t; L = []
    for i in range(1, t+1): L.append((m + i + w0 + f[i], m + i))
    for e in P: L.append((w0 + e - (m + g[e]), w0 + e))
    for i in range(1, 2*m+2-t): L.append((2*(m+t) + i + sig[i], m + t + i))
    return L

def P_ends(m, t):
    a = t // 2
    P = set(range(1, a+1)) | set(range(2*m+2-a, 2*m+2))
    if t % 2: P.add(m+1)
    return P

if __name__ == "__main__":
    sys.path.insert(0, "../topblock2")
    from check import check
    for m in range(1, int(sys.argv[1])+1):
        row = ""
        for t in range(1, 2*m+2):
            P = P_ends(m, t)
            r1, r2 = g1(m, t, P), g2(m, t, P)
            if r1 in (None, "?") or r2 in (None, "?"): row += "." if (r1 is None or r2 is None) else "?"; continue
            r3 = g3(m, t, P)
            if r3 in (None, "?"): row += "c"; continue
            assert check(m, 2*m+1+t, legs(m, t, P, r1, r2, r3)) is True
            row += "Y"
        print(m, row, flush=True)
