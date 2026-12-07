"""usage: runcp.py R h0 t0 "<list of (mu,nu)>" "<test list of (mu,nu)>" time
h = h0 + 2mu, t = t0 + 2nu (coordinates u=mu, w=nu)."""
import sys, json
from cpparam import build, realise
from corecp import target
R = int(sys.argv[1]); h0, t0 = int(sys.argv[2]), int(sys.argv[3])
cs = eval(sys.argv[4]); ts = eval(sys.argv[5]); tm = int(sys.argv[6])
inst = []
for mu, nu in cs:
    h, t = h0 + 2*mu, t0 + 2*nu; n, T = target(h, t); inst.append((n, T, mu, nu))
sol = build(inst, R, time=tm)
print("R", R, "h0", h0, "t0", t0, "->", "found" if isinstance(sol, dict) else sol, flush=True)
if isinstance(sol, dict):
    for r in range(R): print("  piece", r, " ".join(f"{f}={sol[f'{r},{f}']}" for f in "aLd"))
    bad = []
    for mu, nu in ts:
        h, t = h0 + 2*mu, t0 + 2*nu; n, T = target(h, t)
        try:
            sig = realise(sol, R, mu, nu)
            ok = sorted(sig) == list(range(1, n+1)) and sorted(sig.values()) == list(range(1, n+1)) and sorted(i + s for i, s in sig.items()) == sorted(T)
        except Exception: ok = False
        if not ok: bad.append((h, t))
    print("  tests", len(ts), "bad", bad[:20])
    print(json.dumps(sol))
