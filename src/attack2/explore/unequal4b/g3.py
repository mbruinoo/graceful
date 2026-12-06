# g3.py -- Goal 3: which of the excluded vectors (alpha), (beta) and vectors with a hub of size 1 does the
# deal lemma reach from the stored q = 1 cores (stems3/certs_A4.jsonl) or the consecutive-shift q = 2 cores
# (unequal4/consec_cores.jsonl)?  Exact: every arrangement, exact jump-multiset decision.
import sys
from functools import lru_cache
from gencore import load, shifts, placement
from cover import arrangements
from dm import jm_perm, jm_sat, find_jm
from check import check
E = "/home/user/graceful/src/attack2/explore/"

@lru_cache(maxsize=None)
def isjm(X):
    r = jm_perm(list(X), 300_000)
    if r == "timeout": r = jm_sat(list(X), 600)
    if r == "timeout": raise RuntimeError(X)
    return r is not None

def reach(C, sizes):
    q = C["q"]; t = shifts(C); J = C["J"]
    if min(sizes) < q: return None
    for arr in arrangements(sizes):
        d = [x - q for x in arr]
        if sum(a * b for a, b in zip(d, t)): continue
        X = tuple(sorted(t[i] for i in range(J) for _ in range(d[i])))
        if isjm(X): return arr
    return None

def build_and_check(C, arr):
    q = C["q"]; t = shifts(C); J = C["J"]; d = [x - q for x in arr]
    X = sorted(t[i] for i in range(J) for _ in range(d[i])); r = find_jm(X)
    pool = {}
    for i in range(J): pool.setdefault(t[i], []).extend([i] * d[i])
    items = [(pool[r[x] - x].pop(), x, r[x]) for x in sorted(r)]
    m, e, s = placement(C, items)
    return check(J, 4, list(arr), m, e)

def alpha(J):
    for n3 in range(2, J, 2): yield tuple([3] * n3 + [2] * (J - n3))
def beta(J, vmax):
    for v in range(3, vmax + 1, 2): yield tuple([v, v] + [2] * (J - 2))

if __name__ == "__main__":
    cores = [C for C in load(E + "stems3/certs_A4.jsonl") if C["J"] % 2 and C["J"] >= 5] \
          + [C for C in load(E + "unequal4/consec_cores.jsonl") if C["J"] % 2]
    for C in cores:
        J = C["J"]
        if J > int(sys.argv[1]): continue
        res = []
        for v in list(alpha(J)) + list(beta(J, int(sys.argv[2]))):
            a = reach(C, v)
            ok = build_and_check(C, a) if a else None
            res.append((v, "yes" if a and ok is True else ("BAD" if a else "no")))
        print("J=%d q=%d:" % (J, C["q"]), " ".join("%s:%s" % ("".join(map(str, v[:4])) + "..", r) for v, r in res))
