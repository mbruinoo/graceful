# J = 0 mod 4 (k = J/2 = 2s): odd-class copy of Family 2 (Theorem 20.8) on most odd hubs, cross edges fixed;
# hubs near block boundaries are freed and the leftover is solved, expressed relative to multiples of s, and tested at other J.
import sys, itertools
from ortools.sat.python import cp_model
import tmpl
def F2(k):
    s = k // 2; L = {}
    for j in range(s): L[k+j] = 2*s-1-j
    L[k+s] = 3*k+s
    for j in range(1, s): L[k+s+j] = s-j
    for j in range(1, s+1): L[2*k+j] = 4*k+1-j
    for j in range(1, s): L[2*k+s+j] = 3*k+s-j
    L[3*k] = 2*k
    return L
def fixed_edges(J, R):
    k = J//2; s = k//2
    E = [(h, 2*h+2) for h in range(J+1, 2*J-2, 2)] + [(h, 2*h-2*J) for h in range(2*J+5, 3*J, 2)]
    marks = [k, k+s, 2*k, 2*k+s, 3*k]
    for t, f in F2(k).items():
        if min(abs(t-m) for m in marks) <= R: continue
        E.append((2*t-1, 2*f-1))
    return E
def canon(J, e):
    s = J//4
    def c(v):
        m = min(range(17), key=lambda q: abs(v - q*s)); return (m, v - m*s)
    return (c(e[0]), c(e[1]))
def uncanon(J, ce):
    s = J//4; return tuple(m*s + d for m, d in ce)
if __name__ == "__main__":
    R = int(sys.argv[1]); Js = [int(a) for a in sys.argv[2].split(',')]; J0 = Js[0]
    f0 = fixed_edges(J0, R); md, x = tmpl.model(J0, f0)
    if md is None: print('fixed edge invalid'); sys.exit()
    s = cp_model.CpSolver(); s.parameters.enumerate_all_solutions = True; s.parameters.max_time_in_seconds = 300
    cb = tmpl.Col(x, f0, 20000); s.Solve(md, cb); print('solutions at', J0, len(cb.sols), flush=True)
    good = 0
    for sol in cb.sols:
        cl = [canon(J0, e) for e in sol]
        if all(tmpl.check(J, fixed_edges(J, R) + [uncanon(J, ce) for ce in cl], 5) for J in Js[1:]):
            print('FOUND', sorted(cl), flush=True); good += 1
            if good >= 3: break
