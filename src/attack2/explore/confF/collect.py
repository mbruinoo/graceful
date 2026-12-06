import sys, pickle
from fold import solve, blocks, unfold, check_F, show
from Ftypes import *
P = int(sys.argv[1]); Q = int(sys.argv[2]); T = float(sys.argv[3])
res = {}
for q in range(1, Q+1):
    for p in range(0, P+1):
        r = solve(p, q, T)
        if r is None: print(p, q, "none", flush=True); continue
        tau, typ, opt = r
        assert check_F(unfold(tau, typ), p, q)
        Ty = type_of(tau, typ, p, q)
        sol = nullspace_affine(equations(Ty), Ty[0]+3)
        dim = len(sol[1]) if sol else -1
        res[p, q] = (tau, typ, Ty, dim)
        print(p, q, Ty[0], dim, show(tau, typ), flush=True)
pickle.dump(res, open("collect_%d_%d.pkl" % (P, Q), "wb"))
