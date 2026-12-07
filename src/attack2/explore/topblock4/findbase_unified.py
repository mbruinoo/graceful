"""Find and store (CP-SAT) the base blocks of unified.py for one m:
class blocks E_e(m) at split T for T below the reach of the recursion, and direct blocks for the k below that."""
import sys, json
from solve4 import solve
from core import check, is_split
import unified as U
m = int(sys.argv[1]); TL = float(sys.argv[2]) if len(sys.argv) > 2 else 300
es = (1, -1, 3) if m % 2 else (0, 2, -2, 4)
P = {e: U.partner(e) for e in es}
def save(): json.dump(U.BASES, open(U.BASEFILE, 'w'))
def kof(e, T): return T + (e - m)//2
L = {}; dead = {e: set() for e in es}
# lowest T with a block, per class
for e in es:
    T = 1
    while True:
        if T % 3 == (-e) % 3 and kof(e, T) >= 2*m + 1:
            r = solve(m, kof(e, T), splits=[T], time=TL)
            print("lowest?", e, T, "found" if isinstance(r, list) else r, flush=True)
            if isinstance(r, list):
                assert check(m, r) and is_split(r, T)
                U.BASES.setdefault(f"{m}:{e}", {})[str(T)] = r; save(); L[e] = T; break
        T += 1
changed = True
while changed:
    changed = False
    for e in es:
        hi = 3*L[P[e]] + 12
        for T in range(L[e], hi + 1):
            if T % 3 != (-e) % 3 or U.derivable(m, e, T): continue
            r = solve(m, kof(e, T), splits=[T], time=TL)
            print("base", e, T, "k", kof(e, T), "found" if isinstance(r, list) else r, flush=True)
            if isinstance(r, list):
                assert check(m, r) and is_split(r, T)
                U.BASES.setdefault(f"{m}:{e}", {})[str(T)] = r; save()
            else:
                L[e] = T + 3; changed = True; break   # restart this class above the hole
print("class starts L:", L, flush=True)
# direct blocks: k whose class T is below L
cl = (1, -1, 3) if m % 2 else (0, 2, -2)
for k in range(2*m + 1, 3*max(L.values()) + 40):
    e = [e for e in cl if (k + (m - e)//2) % 3 == (-e) % 3][0]
    T = k + (m - e)//2
    if T >= L[e]: continue
    r = solve(m, k, time=TL)
    print("direct", k, "found" if isinstance(r, list) else r, flush=True)
    assert isinstance(r, list) and check(m, r)
    U.BASES.setdefault(f"{m}:direct", {})[str(k)] = r; save()
print("done m =", m, "L =", L)
