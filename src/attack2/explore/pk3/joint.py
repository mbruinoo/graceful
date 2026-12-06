# joint.py -- find an exchange that is affine in k across samples k_s = K0 + P*s, on top of template(x_s),
# x_s = X0 + XI*s variable (X0, XI decision vars).  N exception pairs, each (I_e + A_e s, J_e + B_e s).
import sys
from ortools.sat.python import cp_model
from ex1 import data
def run(K0, P, NS, N, secs=300, xi_range=(0, 6)):
    md = cp_model.CpModel()
    X0 = md.NewIntVar(1, K0//4, 'x0'); XI = md.NewIntVar(xi_range[0], xi_range[1], 'xi')
    W = K0 + P*(NS-1) + 2
    slots = []
    for e in range(N):
        I = md.NewIntVar(1, K0, 'I%d' % e); J = md.NewIntVar(0, K0, 'J%d' % e)
        A = md.NewIntVar(0, P, 'A%d' % e); B = md.NewIntVar(0, P, 'B%d' % e)
        slots.append((I, J, A, B))
    allX = []
    for s in range(NS):
        k = K0 + P*s; m = k//2
        Is, need, Js, S = data(k); Ss = set(S)
        xs = md.NewIntVar(1, k//4, 'x_%d' % s); md.Add(xs == X0 + s*XI)
        X = {(i, j): md.NewBoolVar('') for i in Is for j in Js if i+j in Ss}
        for i in Is: md.Add(sum(X[i, j] for j in Js if (i, j) in X) == need[i])
        for j in Js: md.AddExactlyOne(X[i, j] for i in Is if (i, j) in X)
        for t in S: md.AddExactlyOne(X[i, t-i] for i in Is if (i, t-i) in X)
        # template membership
        inb = {}
        for i in range(m+3, k+1):
            b = md.NewBoolVar(''); md.Add(i <= m + 2*xs).OnlyEnforceIf(b); md.Add(i > m + 2*xs).OnlyEnforceIf(b.Not()); inb[i] = b
        nt = {}
        for (i, j), v in X.items():
            d = j - i
            if i <= m+1: tm = 1 if d == -1 else 0
            elif i == k: tm = 1 if d == -2 else 0     # one copy may be template; second copy counts via need
            elif d == -2: tm = 1 if i % 2 == 0 else inb[i]
            elif d == 2 and i % 2 == 1: tm = inb[i].Not()
            else: tm = 0
            if tm is 1: continue
            if tm is 0: nt[i, j] = v; continue
            n_ = md.NewBoolVar(''); md.AddBoolAnd([v, tm.Not()]).OnlyEnforceIf(n_); md.AddBoolOr([v.Not(), tm]).OnlyEnforceIf(n_.Not())
            nt[i, j] = n_
        # i == k: second copy -- template pair (k,k-2) used at most once; the other copy is an exception slot (k, j != k-2)
        md.Add(sum(nt.values()) == N)
        keys = sorted(nt); idx = {key: n for n, key in enumerate(keys)}
        flat = [nt[key] for key in keys]; codes = [key[0]*W + key[1] for key in keys]
        for (I, J, A, B) in slots:
            pos = md.NewIntVar(0, len(keys)-1, '')
            code = md.NewIntVar(0, W*W, '')
            md.AddElement(pos, codes, code)
            md.Add(code == (I + s*A)*W + J + s*B)
            md.AddElement(pos, flat, 1)
        allX.append((k, X))
    # symmetry: order slots by I*W+J
    for e in range(N-1):
        md.Add(slots[e][0]*W + slots[e][1] < slots[e+1][0]*W + slots[e+1][1])
    sv = cp_model.CpSolver(); sv.parameters.max_time_in_seconds = secs; sv.parameters.num_workers = 8
    st = sv.Solve(md)
    print('K0=%d P=%d NS=%d N=%d' % (K0, P, NS, N), sv.StatusName(st), flush=True)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        print('  x0=%d xi=%d' % (sv.Value(X0), sv.Value(XI)))
        for (I, J, A, B) in slots:
            print('  (i, j) = (%d + %d s, %d + %d s)' % (sv.Value(I), sv.Value(A), sv.Value(J), sv.Value(B)))
        return True
if __name__ == "__main__":
    K0, P, NS, N = map(int, sys.argv[1:5]); secs = float(sys.argv[5]) if len(sys.argv) > 5 else 300
    run(K0, P, NS, N, secs)
