# maxe1: on the hook skeleton (+ x2 pin), find the largest N such that at least N TB stems have
# lb = b2 + 1 (consecutive bottom pair).  Binary search with a cardinality constraint.
import sys, time, json
from hook import top_pins
from bmodel import CNF, build, run_cnf, extract
from pysat.card import CardEnc, EncType

def attempt(J, N, secs):
    pin, tops = top_pins(J)
    sp = {"u1": set(range(J)), "x2": set(range(J, 2 * J - 1)) | {2 * J}}
    E = CNF(); X, info = build(E, J, J, tops, pin, sp)
    zs = []
    for i in range(J):
        if tops[i] != 1: continue
        z = E.var(); zs.append(z)
        LB = X[("lb", i)]
        for b, xb in X[("b2", i)].items():
            E.clause([-z, -xb, LB[b + 1]] if b + 1 in LB else [-z, -xb])
    enc = CardEnc.atleast(lits=zs, bound=N, top_id=E.n, encoding=EncType.seqcounter)
    E.cl += enc.clauses; E.n = max(E.n, enc.nv)
    r = run_cnf(E.cl, "kissat404", secs)
    if isinstance(r, list):
        m = set(x for x in r if x > 0); return extract(lambda x: x in m, X, info)
    return r

if __name__ == "__main__":
    J = int(sys.argv[1]); secs = float(sys.argv[2])
    lo, hi = 0, J - 2; best = None
    while lo < hi:
        mid = (lo + hi + 1) // 2
        t = time.time(); r = attempt(J, mid, secs)
        print(J, "N>=", mid, r if not isinstance(r, dict) else "SAT", round(time.time() - t, 1), flush=True)
        if isinstance(r, dict): lo = mid; best = r; open(f"sol/maxe1_J{J}.json", "w").write(json.dumps(r))
        else: hi = mid - 1
    print("max", lo)
