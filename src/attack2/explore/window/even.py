"""Family E(m,u): top block at offset m with k = 4m+2+2u legs, 0 <= u <= m+1,
built from one solution of CP(m,u) (explicit: ../cpsum/cpsum.py)."""
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'cpsum'))
from cpsum import solve as cp_solve
from fam import legs_from
from core import check

def E_beta(m, u, sigma=None):
    t = 2*m+1+u; n = 2*m+1-u
    if sigma is None: sigma = cp_solve(m, u)
    b = {}
    for i in range(1, u+1):
        b[m+2*i] = m+i                        # G: diffs 1..u
        b[3*t+1-m-2*i] = m+t+1-i              # G': diffs t+1..t+u
    for i in range(1, n+1):
        b[t+u+i] = m+u+n+1-sigma[i]           # core: diffs (2u-m-1) + i + sigma(i)
    return t, b

def E_legs(m, u):
    t, b = E_beta(m, u)
    return legs_from(m, t, b)

if __name__ == '__main__':
    M = int(sys.argv[1]) if len(sys.argv) > 1 else 60
    bad = []; cnt = 0
    for m in range(1, M+1):
        for u in range(0, m+2):
            legs = E_legs(m, u); cnt += 1
            if not check(m, 4*m+2+2*u, legs): bad.append((m, u))
    print(f"E(m,u): checked {cnt} blocks, all m <= {M}, 0 <= u <= m+1; failures: {bad}")
