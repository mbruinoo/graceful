# gadgets.py -- certificates for the gadget families of the reduction (REPORT, Lemma B.3):
#   T: O = {a, b}, a < b;  W: O = {a, b, c}, a < b < c;  L: O = {b, c, c}, (b, c) != (1, 1).
# Certificate: a permutation rho of [1, D] whose jump multiset is 2Q(O), Q(O) = sum of P_b (b in O),
# P_b = {+-1, ..., +-b}.  Usage: python3 gadgets.py N  -> gadgets_N.jsonl.gz
import sys, json, gzip
from itertools import combinations
from dm import find_jm

def Q2(O):
    return sorted(2 * s * v for b in O for v in range(1, b + 1) for s in (1, -1))

def family(N):
    for a, b in combinations(range(1, N + 1), 2): yield "T", (a, b)
    for a, b, c in combinations(range(1, N + 1), 3): yield "W", (a, b, c)
    for b in range(1, N + 1):
        for c in range(1, N + 1):
            if (b, c) != (1, 1): yield "L", (b, c, c)

def jumps_ok(rho, X):
    D = len(X)
    return sorted(rho) == list(range(1, D + 1)) and sorted(rho[x] for x in rho) == list(range(1, D + 1)) \
        and sorted(rho[x] - x for x in rho) == X

if __name__ == "__main__":
    N = int(sys.argv[1]); bad = 0; n = 0
    with gzip.open("gadgets_%d.jsonl.gz" % N, "wt") as out:
        for kind, O in family(N):
            X = Q2(O); r = find_jm(X); n += 1
            if not isinstance(r, dict) or not jumps_ok(r, X):
                bad += 1; print("FAILED", kind, O, r if not isinstance(r, dict) else "bad"); continue
            out.write(json.dumps({"kind": kind, "O": O, "rho": [r[x] for x in range(1, len(X) + 1)]}) + "\n")
    print("N=%d gadgets=%d failed=%d" % (N, n, bad))
