# blockscan.py -- which single reflection blocks (x0-i, y0+i), i < n, between interval pieces of P(k) and R(k)
# (version A) are compatible with some Skolem completion?  Feasibility by CP-SAT at several k.
import sys
sys.path.insert(0, "../a3family")
from design import Pset
from sk_struct import solve


def intervals(S):
    S = sorted(S); out = []; a = S[0]; b = S[0]
    for x in S[1:]:
        if x == b + 1: b = x
        else: out.append((a, b)); a = b = x
    out.append((a, b)); return out


def cands(k):
    J = 8 * k; P = set(Pset(k)); R = set(range(2 * J)) - P
    IP, IR = intervals(P), intervals(R)
    C = set()
    for (a, b) in IP:
        for (c, e) in IR:
            if c < b: continue
            n = min(b - a + 1, e - c + 1)
            if c - b + 2 * (n - 1) <= J and n >= 2:
                C.add((b, c, n))
    return IP, IR, sorted(C)


def fixblock(x0, y0, n):
    return {y0 - x0 + 2 * i: x0 - i for i in range(n)}


if __name__ == "__main__":
    t = float(sys.argv[1]); k = int(sys.argv[2])
    IP, IR, C = cands(k)
    print("P", IP); print("R", IR)
    for (x0, y0, n) in C:
        st, sol = solve(k, t, fix=fixblock(x0, y0, n), obj=False)
        print((x0, y0, n), "diffs", y0 - x0, "..", y0 - x0 + 2 * n - 2, st, flush=True)
