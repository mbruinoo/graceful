# certs.py: solve BP_J (displacement form, unstructured, m2.run) and write verified A = 3 cores.
import sys, json
sys.path.insert(0, "../stems3"); sys.path.insert(0, "../a3bool")
from m2 import run
from bp import to_core
from coord_core import ok
from treecheck import check as tcheck
from verify import is_hook
from mycheck import check as mcheck

def core_from(J, sh, wm):
    part = {}
    for x in range(1, 2 * J + 1): part.setdefault(sh[x], []).append(x)
    return to_core(J, part, {t: wm[p[0]] for t, p in part.items()})

def verify_core(C, Ms=range(2, 9)):
    return (all(ok(C, M) for M in Ms) and all(tcheck(C, M) is True for M in Ms)
            and all(mcheck(C, M) is True for M in Ms) and is_hook(C))

if __name__ == "__main__":
    secs = float(sys.argv[2]); out = sys.argv[3]
    for J in [int(a) for a in sys.argv[1].split(",")]:
        r, dt, _ = run(J, secs)
        if isinstance(r, str): print(J, r, round(dt, 1), flush=True); continue
        C = core_from(J, r[0], r[1]); v = verify_core(C)
        print(J, "SAT", round(dt, 1), "verified", v, flush=True)
        if v: open(out, "a").write(json.dumps(C) + "\n")
