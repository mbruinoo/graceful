# multiplier DDPs: pi(i) = m*i mod (J+1) on [1,J]; displacement sets; pairs (D1,D2) with disjoint B2/H and leaf feasibility
import sys
sys.path.insert(0, '../a4family')
from math import gcd
from leafpair import pair
def ddps(J):
    p = J + 1; out = {}
    for m in range(2, p):
        if gcd(m, p) != 1: continue
        D = [(m*i) % p - i for i in range(1, J+1)]
        if len(set(D)) == J: out[m] = frozenset(D)
    return out
if __name__ == "__main__":
    for J in map(int, sys.argv[1:]):
        ds = ddps(J); print(J, 'multipliers', sorted(ds))
        seen = set()
        for m1, D1 in ds.items():
            for m2, D2 in ds.items():
                B2 = {J + d for d in D1}; H = {2*J + d for d in D2}
                if B2 & H: continue
                key = (D1, D2)
                if key in seen: continue
                seen.add(key)
                F = sorted(set(range(1, 4*J+1)) - B2 - H)
                r = pair(sorted(H), F, 2, secs=20)
                print('  m1', m1, 'm2', m2, r if isinstance(r, str) else 'ok', flush=True)
