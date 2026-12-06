# consec.py -- search (CP-SAT, via stems3/coresat.py) for A=4 cores whose hub shifts are a full interval
# [-k, k] (J = 2k+1) or a punctured interval [-k, k] minus 0 (J = 2k); such a core would give the
# Theorem 21.5 pattern for stems of length 4.  Usage: python3 consec.py q tau J1 J2 ... [secs via env SECS]
import sys, os, json
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "stems3"))
import coresat
from lib import check
q, tau = int(sys.argv[1]), int(sys.argv[2]); secs = float(os.environ.get("SECS", 120))
for J in map(int, sys.argv[3:]):
    A = 4; beta = A + q - tau
    k = J // 2
    T = list(range(-k, k + 1)) if J % 2 else [t for t in range(-k, k + 1) if t]
    def extra(md, W, Lf, dl, J=J, T=T):
        sig = None
        # c = B - s ; s = number of same-side leaves (bottom, since hubs at the bottom) = beta*J - 2J
        c = beta * J - (beta * J - 2 * J)
        for i in range(J):
            md.AddAllowedAssignments([W[i][A]], [[c + t] for t in T])
    C = coresat.solve(J, A, q, tau, secs, extra=extra)
    if isinstance(C, dict):
        C2 = {"J": J, "A": 4, "q": q, "core": [[p, [[s, x] for s, x in lv], d] for p, lv, d in C["core"]]}
        from lib import shifts, deal, concat, core_row
        ok = all(check(J, 4, [q + R] * J, *deal(C2, assign=concat([core_row(C2)] * R))[:2]) is True for R in range(4))
        print(J, q, tau, "FOUND shifts", sorted(shifts(C2)), "checked", ok, flush=True)
        with open("consec_cores.jsonl", "a") as f: f.write(json.dumps(C2) + "\n")
    else:
        print(J, q, tau, C, flush=True)
