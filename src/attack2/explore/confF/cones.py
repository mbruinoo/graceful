import pickle, numpy as np
from collections import Counter
from fractions import Fraction as Fr
from math import lcm
fams = pickle.load(open("fams.pkl", "rb"))
print(Counter(den for T, M, den in fams))
# cone: angle interval where all b p + c q > 0, (p,q)=(cos,sin), angle in (0, pi/2]
import math
def cone(M):
    lo, hi = 0.0, math.pi/2
    for a, b, c in M:
        # b cos t + c sin t > 0
        if b == 0 and c == 0:
            continue
        phi = math.atan2(c, b)  # b cos + c sin = r cos(t - phi) > 0 <=> |t-phi| < pi/2
        l, h = phi - math.pi/2, phi + math.pi/2
        # intersect [lo,hi] with (l,h) mod 2pi -- shift into range near [0,pi/2]
        for k in (-1, 0, 1):
            L, H = l + 2*math.pi*k, h + 2*math.pi*k
            if H > lo and L < hi:
                lo, hi = max(lo, L), min(hi, H); break
        else:
            return None
    return (lo, hi) if lo < hi - 1e-12 else None
res = []
for T, M, den in fams:
    cn = cone(M)
    if cn is None: continue
    res.append((T, M, den, cn))
print(len(res), "with open cone")
L = lcm(*set(d for _, _, d, _ in res))
print("L", L)
pickle.dump(res, open("cones.pkl", "wb"))
# for each residue class (p mod L, q mod L), union of cones of families with matching residues
gaps = {}
for rp in range(L):
    for rq in range(L):
        ivs = []
        for T, M, den, cn in res:
            if all((a + b*rp + c*rq) % den == 0 for a, b, c in M): ivs.append(cn)
        ivs.sort()
        cur = 0.0; holes = []
        for l, h in ivs:
            if l > cur + 1e-12: holes.append((cur, l))
            cur = max(cur, h)
        if cur < math.pi/2 - 1e-12: holes.append((cur, math.pi/2))
        gaps[rp, rq] = holes
bad = {k: v for k, v in gaps.items() if v}
print("residue classes with holes:", len(bad), "of", L*L)
for k, v in list(bad.items())[:40]:
    print(k, [(round(math.tan(a), 4), round(math.tan(b), 4) if b < 1.5707 else 'inf') for a, b in v])
