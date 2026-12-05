# certs.py -- find one core certificate per J (CP-SAT), verify it, append to certs_A<A>.jsonl.
#   python3 certs.py A J1 J2 [secs]
# A = 3: uniform core q=2, tau=3 (a3reg.py);  A = 4: uniform core q=1, tau=2 (coresat.py).
# Every certificate is checked by verify_core.verify (the Core Lemma hypotheses) and, as a spot check,
# the realised placements for a few M are checked against the definition by check3.check.
import sys, json
from verify_core import verify
from coresat import realise, solve as csolve
from check3 import check
import a3reg

def find(A, J, secs):
    if A == 3:
        r = a3reg.solve(J, secs, objective=False)
        return a3reg.to_core(J, r[0]) if isinstance(r, tuple) else None
    if A == 4:
        def ex(md, W, Lf, dl):
            for i in range(J): md.Add(sum(s for s, c in Lf[i]) == 1)
        C = csolve(J, 4, 1, 2, secs, extra=ex)
        return C if isinstance(C, dict) else None
    raise ValueError

if __name__ == "__main__":
    A, J1, J2 = map(int, sys.argv[1:4]); secs = float(sys.argv[4]) if len(sys.argv) > 4 else 300
    out = open("certs_A%d.jsonl" % A, "a")
    for J in range(J1, J2 + 1):
        C = find(A, J, secs)
        if C is None: print(A, J, "not found", flush=True); continue
        v = verify(C)
        sp = set(check(J, A, M, realise(C, M)) for M in (C["q"], C["q"] + 1, C["q"] + 4))
        print(A, J, v, sp, flush=True)
        if v == "ok":
            out.write(json.dumps({k: C[k] for k in ("J", "A", "q", "tau", "beta", "core")}) + "\n"); out.flush()
