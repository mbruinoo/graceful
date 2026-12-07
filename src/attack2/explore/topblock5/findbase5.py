"""Find and store (CP-SAT) the base blocks of the class recursion for one odd m.
usage: python3 findbase5.py m timelimit workers
Phase 1: per class e, the least class T with a block (every smaller class T with k >= 2m+1 is solved too,
         status recorded as found / UNSAT / timeout).
Phase 2: every class T from L_e up to 3 L_p + p - 2 (p = partner) that is not derivable is solved;
         a failure moves L_e above it.
Phase 3: direct blocks for every k >= 2m+1 whose class T is below L_e.
Everything solved is recorded in results5.json (key "m:e:T" or "m:direct:k")."""
import sys, os, json, time
from solve5 import solve
import tb5
m = int(sys.argv[1]); TL = float(sys.argv[2]); W = int(sys.argv[3])
RES = os.path.join(tb5.HERE, 'results5.json')
try: R = json.load(open(RES))
except Exception: R = {}
B = tb5.BASES
def save():
    json.dump(B, open(tb5.BASEFILE, 'w')); json.dump(R, open(RES, 'w'), indent=0)
es = tb5.classes(m)
def has(e, T): return str(T) in B.get(f"{m}:{e}", {})
def run(key, k, sp):
    if key in R and R[key]['status'] in ('found', 'UNSAT'): return R[key]['status']
    r, dt = solve(m, k, splits=sp, time=TL, workers=W)
    st = 'found' if isinstance(r, list) else ('UNSAT' if r is None else 'timeout')
    if st == 'found':
        assert len(r) == k and tb5.check(m, r) and tb5.replay(m, r) and all(tb5.is_split(r, T) for T in sp)
    R[key] = dict(status=st, k=k, sec=round(dt, 1), limit=TL, workers=W)
    print(key, 'k', k, st, round(dt, 1), flush=True)
    return st, r
def solve_class(e, T):
    key = f"{m}:{e}:{T}"
    if has(e, T): return 'found'
    out = run(key, tb5.kof(m, e, T), [T])
    if isinstance(out, tuple):
        st, r = out
        if st == 'found': B.setdefault(f"{m}:{e}", {})[str(T)] = r
        save(); return st
    return out
L = {}
for e in es:
    T = 1
    while True:
        if T % 3 == (-e) % 3 and tb5.kof(m, e, T) >= 2*m + 1:
            if solve_class(e, T) == 'found': L[e] = T; break
        T += 1
print("lowest found:", L, flush=True)
def derivable(e, T):
    ep, Tp, s = tb5.source(m, e, T)
    return Tp >= L[ep] and good(ep, Tp)
memo = {}
def good(e, T):        # has a block, stored or derived (within the current L)
    if has(e, T): return True
    if T < L[e]: return False
    if (e, T) not in memo: memo[(e, T)] = derivable(e, T)
    return memo[(e, T)]
changed = True
while changed:
    changed = False; memo.clear()
    for e in es:
        p = tb5.partner(e); hi = 3*L[p] + p - 2
        for T in range(L[e], hi + 1):
            if T % 3 != (-e) % 3 or has(e, T): continue
            ep, Tp, s = tb5.source(m, e, T)
            if Tp >= L[ep] and Tp < T and good(ep, Tp): continue
            if solve_class(e, T) != 'found':
                L[e] = T + 3; changed = True; break
        if changed: break
print("class starts L:", L, flush=True)
for k in range(2*m + 1, 10**6):
    e = [e for e in es if tb5.Tof(m, e, k) % 3 == (-e) % 3][0]
    if all(tb5.Tof(m, ee, k) >= L[ee] + 3 for ee in es): break
    if tb5.Tof(m, e, k) >= L[e]: continue
    key = f"{m}:direct:{k}"
    if str(k) in B.get(f"{m}:direct", {}): continue
    out = run(key, k, [])
    if isinstance(out, tuple) and out[0] == 'found': B.setdefault(f"{m}:direct", {})[str(k)] = out[1]
    save()
print("done m =", m, "L =", L, flush=True)
