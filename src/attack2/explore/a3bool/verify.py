# verify.py: check stored A = 3 cores with two independent checkers (treecheck.py, coord_core.ok),
# and for hook cores also that the top is exactly the shifted Theorem 20.8 family.
import json, sys
sys.path.insert(0, "../stems3")
from coord_core import ok
from treecheck import check
from hook import top_pins

def is_hook(C):
    J = C["J"]
    if J % 4 not in (2, 3): return False
    pin, tops = top_pins(J)
    for i, ((u1, b2, h), lv, d) in enumerate(sorted(C["core"], key=lambda c: c[2])):
        if d != J + 1 + i or {h} != pin["h"][i] or set(v for t, v in lv if t) != pin["lt"][i]: return False
    return sorted(c[0][0] for c in C["core"]) == list(range(J))

if __name__ == "__main__":
    for f in sys.argv[1:]:
        for line in open(f):
            C = json.loads(line)
            Ms = range(2, 9)
            a = all(check(C, M) is True for M in Ms); b = all(ok(C, M) for M in Ms)
            print(f, C["J"], "treecheck", a, "coord_core", b, "hook-skeleton", is_hook(C))
