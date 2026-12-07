"""Mirror (BB) frame for odd k = 2t+1 with the loop inside the X range:
X = [m+1, m+t+2] minus {z, 2z} (loop: outer z, d z, inner 2z),
region = [m+t+3, m+4t+2] (3t labels), relative r = label - (m+t+2) in [1, 3t].
P mu-symmetric (mu(r) = 3t+1-r), beta: P -> X, alpha(mu p) = beta(p), D = P - beta, S = mu(D).
Need D, P, mu(D) to tile [1, 3t]."""
import sys
sys.path.insert(0, '../window')
from ortools.sat.python import cp_model
from core import check

def legs_sym(m, t, z, beta):
    base = m+t+2; legs = [(2*z, z)]
    for p, x in beta.items():
        e = base + p
        legs.append((e - x, e))                    # difference leg
        legs.append((base + 3*t+1-p + x, x))       # sum leg: outer x, d = mu(p)
    return legs

def symloop(m, t, z, T=30, workers=1, extra=None, seed=0):
    base = m+t+2; n3 = 3*t
    X = [x for x in range(m+1, base+1) if x not in (z, 2*z)]
    if len(X) != t: return None
    M = cp_model.CpModel()
    inP = {r: M.NewBoolVar('') for r in range(1, n3+1)}
    y = {}
    for r in range(1, n3+1):
        for x in X:
            d = r + base - x - base   # relative of absolute (base+r - x) = r - x + 0 ... absolute diff
            a = base + r - x          # absolute inner
            if a > base: y[r, x] = M.NewBoolVar('')
    for r in range(1, n3+1):
        M.Add(inP[r] == inP[n3+1-r])
        M.Add(sum(y[r, x] for x in X if (r, x) in y) == inP[r])
    for x in X:
        M.AddExactlyOne([y[r, x] for r in range(1, n3+1) if (r, x) in y])
    cov = {r: [] for r in range(1, n3+1)}
    for (r, x), v in y.items():
        d = r - x                  # relative position of the inner p - x
        cov[d].append(v); cov[n3+1-d].append(v)
    for r in range(1, n3+1):
        M.Add(inP[r] + sum(cov[r]) == 1)
    if extra: extra(M, inP, y, X)
    S = cp_model.CpSolver(); S.parameters.max_time_in_seconds = T
    S.parameters.num_workers = workers; S.parameters.random_seed = seed
    st = S.Solve(M)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        beta = {r: x for (r, x), v in y.items() if S.Value(v)}
        legs = legs_sym(m, t, z, beta)
        assert check(m, 2*t+1, legs), (m, t, z)
        return beta
    return 'inf' if st == cp_model.INFEASIBLE else '?'

if __name__ == '__main__':
    m0, m1 = int(sys.argv[1]), int(sys.argv[2])
    T = float(sys.argv[3]) if len(sys.argv) > 3 else 20
    for m in range(m0, m1+1):
        for k in range(4*m+3, 6*m+2, 2):
            t = (k-1)//2; row = ''
            for z in range(m+1, (m+t+2)//2 + 1):
                r = symloop(m, t, z, T)
                row += '#' if isinstance(r, dict) else ('.' if r == 'inf' else ('?' if r == '?' else '-'))
            print(m, k, 'z from', m+1, row, flush=True)
