"""Phase 2 of findbase5.py for ONE class, so that the classes can run in parallel.
usage: python3 phase2.py m e L_e L_partner timelimit workers
Solves every class-e T in [L_e, 3 L_p + p - 2] whose recursion source (class p, T_src) is below L_p
(sources >= L_p have blocks by the induction).  Writes p2_<m>_<e>.json: {T: {"status", "sec", "legs"}}.
merge_p2.py moves the found blocks into bases5.json and the statuses into results5.json."""
import sys, os, json
from solve5 import solve
import tb5
import glob
m, e, Le, Lp, TL, W = map(float, sys.argv[1:7]); m, e, Le, Lp, W = int(m), int(e), int(Le), int(Lp), int(W)
desc = len(sys.argv) > 7 and sys.argv[7] == 'desc'          # optional: walk downwards (second process)
p = tb5.partner(e); thr = 3*Lp + p - 2
OUT = os.path.join(tb5.HERE, f"p2_{m}_{e}{'_desc' if desc else ''}.json")
try: D = json.load(open(OUT))
except Exception: D = {}
def done_elsewhere(T):
    for f in glob.glob(os.path.join(tb5.HERE, f"p2_{m}_{e}*.json")):
        try: d = json.load(open(f)).get(str(T))
        except Exception: continue
        if d and d['status'] in ('found', 'UNSAT'): return True
    return False
for T in (range(thr, Le - 1, -1) if desc else range(Le, thr + 1)):
    if T % 3 != (-e) % 3 or str(T) in tb5.BASES.get(f"{m}:{e}", {}): continue
    if done_elsewhere(T): continue
    ep, Tp, s = tb5.source(m, e, T)
    if Tp >= Lp: print(m, e, T, "derivable from", ep, Tp, flush=True); continue
    k = tb5.kof(m, e, T)
    r, dt = solve(m, k, splits=[T], time=TL, workers=W)
    st = 'found' if isinstance(r, list) else ('UNSAT' if r is None else 'timeout')
    if st == 'found': assert len(r) == k and tb5.check(m, r) and tb5.replay(m, r) and tb5.is_split(r, T)
    D[str(T)] = dict(status=st, k=k, sec=round(dt, 1), limit=TL, workers=W, legs=r if st == 'found' else None)
    json.dump(D, open(OUT, 'w'))
    print(f"{m}:{e}:{T} k {k} {st} {dt:.1f}", flush=True)
print("phase2 done", m, e, flush=True)
