# like tmpl.py, with the A-block split at t = k + s + dl (s = k/2): A1 -> 2k+ca-t, A2 -> 2k+ca-2-t
import sys, itertools
from ortools.sat.python import cp_model
import tmpl
def base_edges(J, p):
    a0, a1, ca, dl, u0, u1, cu = p; k = J//2; s = k//2
    E = [(h, 2*h+2) for h in range(J+1, 2*J-2, 2)] + [(h, 2*h-2*J) for h in range(2*J+5, 3*J, 2)]
    m = k + s + dl
    for t in range(k+1+a0, m+1): E.append((2*t-1, 2*(2*k+ca-t)-1))
    for t in range(m+1, 2*k-a1): E.append((2*t-1, 2*(2*k+ca-2-t)-1))
    for t in range(2*k+3+u0, 3*k+1-u1): E.append((2*t-1, 2*(6*k+cu-t)-1))
    return E
if __name__ == "__main__":
    Js = [int(a) for a in sys.argv[1].split(',')]; J0 = Js[0]
    for p in itertools.product(range(0, 2), range(1, 4), range(-1, 2), range(-2, 3), range(0, 4), range(0, 3), range(-1, 6, 2)):
        fixed0 = base_edges(J0, p)
        md, x = tmpl.model(J0, fixed0)
        if md is None: continue
        s = cp_model.CpSolver(); s.parameters.enumerate_all_solutions = True; s.parameters.max_time_in_seconds = 20
        cb = tmpl.Col(x, fixed0, 500); s.Solve(md, cb)
        for sol in cb.sols:
            cl = [tmpl.canon(J0, e) for e in sol]
            if all(tmpl.check(J, base_edges(J, p) + [tmpl.uncanon(J, ce) for ce in cl]) for J in Js[1:]):
                print('FOUND', p, sorted(cl), flush=True)
                break
