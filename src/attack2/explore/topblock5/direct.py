"""Direct blocks (no split required) for the k at offset m whose class T lies below L_e.
usage: python3 direct.py m L1 Lm1 L3 timelimit workers   -> direct_<m>.json"""
import sys, os, json
from solve5 import solve
import tb5
m, L1, Lm1, L3, TL, W = map(float, sys.argv[1:7]); m, W = int(m), int(W)
L = {1: L1, -1: Lm1, 3: L3}
OUT = os.path.join(tb5.HERE, f"direct_{m}.json")
try: D = json.load(open(OUT))
except Exception: D = {}
k = 2*m + 1
while not all(tb5.Tof(m, e, k) >= L[e] + 3 for e in L):
    e = [e for e in L if tb5.Tof(m, e, k) % 3 == (-e) % 3][0]
    if tb5.Tof(m, e, k) < L[e] and not (str(k) in D and D[str(k)]['status'] == 'found'):
        r, dt = solve(m, k, time=TL, workers=W)
        st = 'found' if isinstance(r, list) else ('UNSAT' if r is None else 'timeout')
        if st == 'found': assert len(r) == k and tb5.check(m, r) and tb5.replay(m, r)
        D[str(k)] = dict(status=st, k=k, sec=round(dt, 1), limit=TL, workers=W, legs=r if st == 'found' else None)
        json.dump(D, open(OUT, 'w')); print(f"{m}:direct:{k} {st} {dt:.1f}", flush=True)
    k += 1
print("direct done", flush=True)
