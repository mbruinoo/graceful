"""Take the spiral types (labels = P m + Q) of a spider (L, T) found by typesT.py in deal
data, check that each type gives a valid deal for every L in its residue class in
[LMIN, LMAX] (direct check of the definition, O(m) per L), and list the L covered by no type.
Usage: python3 verify_typesT.py deals.txt LDATA LMIN LMAX t1 t2 ...
  (types are read from deals.txt for L >= LDATA)"""
import sys, re, math, subprocess
from fractions import Fraction as F

fn, Ldata, Lmin, Lmax = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
T = list(map(int, sys.argv[5:]))
out = subprocess.run([sys.executable, __file__.rsplit('/', 1)[0] + '/typesT.py', fn, str(Ldata)],
                     capture_output=True, text=True).stdout
types = []
for line in out.splitlines():
    mt = re.match(r"labels = \[(.*?)\] m \+ \[(.*?)\] ;", line)
    if mt:
        P = [F(x.strip().strip("'")) for x in mt.group(1).split(',')]
        Q = [F(x.strip().strip("'")) for x in mt.group(2).split(',')]
        types.append((P, Q))
nT = sum(T)


def deal_ok(m, labels):
    # labels: short-leg labels, leg by leg; long leg = zigzag of the rest
    if len(set(labels)) != len(labels) or not all(1 <= x <= m for x in labels):
        return False
    hole = set(labels)
    lens = []
    i = 0
    for t in T:
        prev, pl = 0, None
        for _ in range(t):
            x = labels[i]; i += 1
            d = abs(x - prev)
            if pl is not None and not d < pl:
                return False
            lens.append(d); pl = d; prev = x
    X = [x for x in range(m + 1) if x not in hole]
    lo, hi = 1, len(X) - 1
    pos, up, prevd = 0, True, m + 1
    while lo <= hi:
        nx = X[hi] if up else X[lo]
        if up: hi -= 1
        else: lo += 1
        d = abs(nx - pos)
        if not d < prevd:
            return False
        lens.append(d); prevd = d; pos = nx; up = not up
    return sorted(lens) == list(range(1, m + 1))


covered = set()
bad = []
for P, Q in types:
    d = 1
    for x in P + Q:
        d = math.lcm(d, x.denominator)
    first = None
    for L in range(Lmin, Lmax + 1):
        m = L + nT
        v = [p * m + q for p, q in zip(P, Q)]
        if any(x.denominator != 1 for x in v):
            continue
        if deal_ok(m, [int(x) for x in v]):
            covered.add(L)
        else:
            bad.append((L, [str(x) for x in P]))
print("types:", len(types), "; type instances that are NOT deals:", len(bad), bad[:6])
unc = [L for L in range(Lmin, Lmax + 1) if L not in covered]
print("L in [%d,%d] with no deal from these types:" % (Lmin, Lmax), unc)
