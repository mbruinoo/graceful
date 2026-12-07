"""Interval-gadget search: can [m+1, m+2k] be tiled by closed gadgets?
R(z,L): outer [z+1,z+L] rotated, inner interval centred at 2*centre.
B(a,y,L): outer A=[a+1,a+L], Y=[y+1,y+L]; A->Y sums, Y->A differences.
Exploration only."""
import sys
from ortools.sat.python import cp_model

def cands(m, k):
    N = m + 2*k; lo = m+1
    out = []
    for L in range(1, 2*k, 2):
        h = (L-1)//2
        for z in range(lo-1, N):
            Z = list(range(z+1, z+L+1)); I = list(range(2*z+h+2, 2*z+3*h+3))
            S = Z + I
            if max(S) <= N and len(set(S)) == len(S):
                out.append((('R', z, L), S))
        for a in range(lo-1, N):
            for y in range(a+L, N):
                A = list(range(a+1, a+L+1)); Y = list(range(y+1, y+L+1))
                if y + 1 <= 2*(a+L): continue  # crude d<u for diff legs, refined below
                D = list(range(y-a-h, y-a+h+1)); T = list(range(a+y+L+1-h, a+y+L+2+h))
                S = A + Y + D + T
                if min(S) < lo or max(S) > N or len(set(S)) != len(S): continue
                out.append((('B', a, y, L), S))
    return out

def search(m, k, t=30):
    N = m + 2*k
    C = cands(m, k)
    M = cp_model.CpModel()
    x = [M.NewBoolVar('') for _ in C]
    cov = {l: [] for l in range(m+1, N+1)}
    for i, (g, S) in enumerate(C):
        for l in S: cov[l].append(x[i])
    for l in cov: M.AddExactlyOne(cov[l])
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = t; S.parameters.num_workers = 2
    r = S.Solve(M)
    if r in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return [C[i][0] for i in range(len(C)) if S.Value(x[i])]
    return None if r == cp_model.INFEASIBLE else '?'

if __name__ == '__main__':
    for m in range(1, int(sys.argv[1])+1):
        row = []
        for k in range(2*m+1, 6*m+5):
            r = search(m, k)
            row.append('.' if r is None else ('?' if r == '?' else '#'))
            if r not in (None, '?') and k > 4*m+2: print(m, k, r)
        print(m, ''.join(row), flush=True)
