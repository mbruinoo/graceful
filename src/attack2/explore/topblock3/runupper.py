"""usage: runupper.py which(G1|G2) R m0 a0 "<(mu,nu) list>" "<test list>" time [out.json]
m = m0 + 2mu, a = a0 + 2nu  (coordinates u = mu, w = nu)."""
import sys, json
from pmatch import build, realise
from upper import P_up
which, R, m0, a0 = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
cs, ts, tm = eval(sys.argv[5]), eval(sys.argv[6]), int(sys.argv[7])
def inst(mu, nu):
    m, a = m0 + 2*mu, a0 + 2*nu; t = m + 1 + a; P = P_up(m, a)
    if which == "G1":
        return (list(range(1, t+1)), P, list(range(m+2, m+2+t)), mu, nu, None), +1, m, a
    # G2: e in P -> j, value e - j in [m+1-t, m], 2j < m+1+t+e  <=>  e - 2j + (m+1+t) > 0
    return (P, list(range(1, t+1)), list(range(m+1-t, m+1)), mu, nu, [(1, -2, m+1+t)]), -1, m, a
I = [inst(mu, nu)[0] for mu, nu in cs]; op = inst(*cs[0])[1]
sol = build(I, R, op, time=tm)
print(which, "R", R, "m0", m0, "a0", a0, "->", "found" if isinstance(sol, dict) else sol, flush=True)
if isinstance(sol, dict):
    for r, k in enumerate(sol["kinds"]): print("  piece", r, k, " ".join(f"{F}={sol['coef'][f'{r},{F}']}" for F in "XYL"))
    bad = []
    for mu, nu in ts:
        (A, B, T, u, w, extra), op, m, a = inst(mu, nu)
        try:
            f = realise(sol, mu, nu)
            ok = sorted(f) == sorted(A) and sorted(f.values()) == sorted(B) and sorted(x + op*y for x, y in f.items()) == sorted(T)
            if ok and extra: ok = all(e - 2*j + (m + 1 + m + 1 + a) > 0 for e, j in f.items())
        except Exception as ex: ok = False
        if not ok: bad.append((m, a))
    print("  tests", len(ts), "bad", bad[:30])
    if len(sys.argv) > 8: json.dump(sol, open(sys.argv[8], "w"))
