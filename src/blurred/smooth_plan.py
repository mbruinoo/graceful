"""Lead 3 of EVEN_BRANCHES.md: is there a smooth low/high plan for a long row of small trees ("units") of spine and light branches?
Time 0..1; spine only on [0,S] and [1-S,1]; between, light branches take the share r of the time at a constant rate.
m(s,y) = density of contacts at time y whose spine node sits at time s; every contact is opposite its spine node, so (P = Q) its slot is (s+y)/2.
Wanted: contacts at the constant rate in y on [S,1-S]; the same constant rate for the slots; at each s as much as the spine walked there brings.
A linear program finds the smallest possible peak of m, in units where the average is 1.  It is a grid computation, not a proof.
python3 smooth_plan.py"""
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import lil_matrix
def plan(N, a, r):                                    # N cells, S = a/N, share r
    mid = lambda i: a <= i < N-a
    speed = np.array([1-r if mid(i) else 1.0 for i in range(N)]); tot = N-2*a
    hub = speed/speed.sum()*tot                        # contacts per cell of s; tags and slots: 1 per middle cell
    var = [(i, j) for i in range(N) for j in range(N) if mid(j)]
    A = lil_matrix((3*N, len(var)+1)); b = np.zeros(3*N); A2 = lil_matrix((len(var), len(var)+1))
    for k, (i, j) in enumerate(var):
        A[i, k] = 1; A[N+j, k] = 1; q = (i+j)/2                # slot: cell (i+j)/2, half to each neighbour if between two
        for c in ((i+j)//2, (i+j+1)//2): A[2*N+c, k] += .5
        A2[k, k] = 1; A2[k, len(var)] = -1
    b[:N] = hub; b[N:2*N] = b[2*N:] = [1.0*mid(i) for i in range(N)]
    c = np.zeros(len(var)+1); c[-1] = 1
    R = linprog(c, A_ub=A2.tocsr(), b_ub=np.zeros(len(var)), A_eq=A.tocsr(), b_eq=b, method="highs", options={"time_limit": 20})
    return R.fun*N if R.status == 0 else None
for a, d in ((1, 10), (1, 8), (1, 5), (1, 4)):
    for r in (.2, .5, .8):
        print(f"S={a/d:.3f} light share {r}: smallest peak at grid 20, 40:", *[None if (p := plan(N, a*N//d, r)) is None else round(p, 2) for N in (20, 40)] if d in (10, 5, 4) else ["-"], flush=True)
