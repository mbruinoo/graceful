import pickle, math, sys
from collections import Counter
from math import lcm
res = pickle.load(open("cones.pkl", "rb"))
L = int(sys.argv[1])
sel = [r for r in res if L % r[2] == 0]
print(len(sel), "families with den |", L, Counter(r[2] for r in res))
holes_all = {}
for rp in range(L):
    for rq in range(L):
        ivs = sorted(cn for T, M, den, cn in sel if all((a + b*rp + c*rq) % den == 0 for a, b, c in M))
        cur = 0.0; holes = []
        for l, h in ivs:
            if l > cur + 1e-12: holes.append((cur, l))
            cur = max(cur, h)
        if cur < math.pi/2 - 1e-12: holes.append((cur, math.pi/2))
        holes_all[rp, rq] = holes
for k, v in sorted(holes_all.items()):
    print(k, [(round(math.tan(a), 4), round(math.tan(b), 4) if b < 1.5707 else 'inf') for a, b in v])
