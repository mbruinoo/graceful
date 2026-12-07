"""Retry class cases below the current L_e with a longer limit.
usage: python3 lowretry.py m timelimit workers e:T [e:T ...]  -> appends to lowretry_<m>.json"""
import sys, os, json
from solve5 import solve
import tb5
m, TL, W = int(sys.argv[1]), float(sys.argv[2]), int(sys.argv[3])
OUT = os.path.join(tb5.HERE, f"lowretry_{m}.json")
try: D = json.load(open(OUT))
except Exception: D = {}
for a in sys.argv[4:]:
    e, T = map(int, a.split(':')); k = tb5.kof(m, e, T)
    r, dt = solve(m, k, splits=[T], time=TL, workers=W)
    st = 'found' if isinstance(r, list) else ('UNSAT' if r is None else 'timeout')
    if st == 'found': assert tb5.check(m, r) and tb5.replay(m, r) and tb5.is_split(r, T)
    D[f"{e}:{T}"] = dict(status=st, k=k, sec=round(dt, 1), limit=TL, workers=W, legs=r if st == 'found' else None)
    json.dump(D, open(OUT, 'w')); print(f"{m}:{e}:{T} k {k} {st} {dt:.1f}", flush=True)
