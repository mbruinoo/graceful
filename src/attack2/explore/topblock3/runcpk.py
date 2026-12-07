"""CP(h,s) parametric search with general piece kinds (pmatch).  usage:
runcpk.py R h0 s0 dh ds "<(mu,nu) list>" "<tests>" time [out]   h = h0 + dh_u*mu + dh_w*nu etc:
coordinates: h = h0 + 2*mu, s = s0 + ds*mu + 2*nu ... (ds given)."""
import sys, json
from pmatch import build, realise
from frame import cp_target, is_cp
R, h0, s0, dsmu = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
cs, ts, tm = eval(sys.argv[5]), eval(sys.argv[6]), int(sys.argv[7])
def hs(mu, nu): return h0 + 2*mu, s0 + dsmu*mu + 2*nu
I = []
for mu, nu in cs:
    h, s = hs(mu, nu); n, T = cp_target(h, s)
    I.append((list(range(1, n+1)), list(range(1, n+1)), sorted(T), mu, nu, None))
sol = build(I, R, +1, time=tm)
print("CPk R", R, "h0", h0, "s0", s0, "ds/mu", dsmu, "->", "found" if isinstance(sol, dict) else sol, flush=True)
if isinstance(sol, dict):
    for r, k in enumerate(sol["kinds"]): print("  piece", r, k, " ".join(f"{F}={sol['coef'][f'{r},{F}']}" for F in "XYL"))
    bad = []
    for mu, nu in ts:
        h, s = hs(mu, nu)
        if not (0 <= s <= h+1): continue
        try: ok = is_cp(h, s, realise(sol, mu, nu))
        except Exception: ok = False
        if not ok: bad.append((h, s))
    print("  tests bad", bad[:30], flush=True)
    if len(sys.argv) > 8: json.dump(sol, open(sys.argv[8], "w"))
