# exp3: TB config with consecutive bottom pairs lb = b2 + 1 (so b2 odd, x4 = x3 + 1).
import sys, time
from bmodel import solve_sat
def consec(E, X, info):
    J = info["J"]
    for i in range(J):
        LB = X[("lb", i)]
        for b, xb in X[("b2", i)].items():
            E.clause([-xb, LB[b + 1]] if b + 1 in LB else [-xb])
for J in [int(x) for x in sys.argv[1].split(",")]:
    t = time.time()
    r = solve_sat(J, J, [1]*J, extra=consec, solver=sys.argv[2])
    print(J, r if not isinstance(r, dict) else "SAT", round(time.time()-t, 1), flush=True)
    if isinstance(r, dict):
        import json; open(f"exp3_J{J}.json", "w").write(json.dumps(r))
