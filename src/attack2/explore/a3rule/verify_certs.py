# verify_certs.py -- run treecheck (independent) and stems3/coord_core.ok on the stored a3family q=2 cores.
import sys, json
sys.path.insert(0, "../stems3")
from coord_core import ok
from treecheck import check, core_of
for line in open("../a3family/certs_Py.jsonl"):
    C = json.loads(line); J = C["J"]
    p = {}; h = {}; f = {}
    for (c1, c2, c3), lv, dl in C["core_q2"]:
        p[c2], h[c2], f[c2] = c1, c3, lv[0][1]
    r1 = check(J, p, h, f, Ms=range(1, 8), q=1); r2 = check(J, p, h, f, Ms=range(2, 8), q=2)
    c1 = all(ok(core_of(J, p, h, f, 1), M) for M in (1, 2, 5)); c2 = all(ok(core_of(J, p, h, f, 2), M) for M in (2, 3, 6))
    print(J, r1, r2, c1, c2, flush=True)
