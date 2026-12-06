# Library of provably-JM multisets; exact cover of Q(O) by library pieces + balanced 2-partition.
import sys, itertools
from collections import Counter
def P(k): return [s*v for v in range(1, k+1) for s in (1, -1)]
def R(k): return [k - 1 - 2*i for i in range(k)]
def M(t): return [2*x for x in P(t)] + R(t)
def Mp(t): return [2*x for x in P(t)] + R(t+1)
def base(V):
    B = {}
    def add(name, X):
        X = tuple(sorted(X))
        if X and max(abs(x) for x in X) <= 3*V and X not in B: B[X] = name
    for k in range(1, 2*V+2):
        add("Z%d" % k, [0]*k); add("R%d" % k, R(k)); add("P%d" % k, P(k)); add("I%d" % k, list(range(-k, k+1)))
        add("M%d" % k, M(k)); add("M'%d" % k, Mp(k))
    return B
def library(V, Qc):
    B = base(V); L = {}
    def add(name, X):
        X = tuple(sorted(X)); c = Counter(X)
        if 0 in c: return
        if any(c[v] > Qc[v] for v in c): return
        if X not in L: L[X] = name
    for X, nm in B.items(): add(nm, X)
    items = list(B.items())
    for (Y, n1), (Y2, n2) in itertools.product(items, repeat=2):
        add("LR(%s,%s)" % (n1, n2), [y + len(Y2) for y in Y] + [y - len(Y) for y in Y2])
        if len(Y) == len(Y2):
            add("SW(%s,%s)" % (n1, n2), [2*y + 1 for y in Y] + [2*y - 1 for y in Y2])
            add("DB(%s,%s)" % (n1, n2), [2*y for y in Y] + [2*y for y in Y2])
    # unions of two library pieces are unions anyway (handled by cover)
    return L
def covers(Qc, L):
    pieces = [(Counter(X), X, nm) for X, nm in L.items()]
    vals = sorted(Qc, key=lambda v: -abs(v))
    out = []
    def rec(rem, chosen):
        if not +rem: out.append(list(chosen)); return len(out) > 2000
        v = max((x for x in rem if rem[x] > 0), key=lambda x: (abs(x), x))
        for c, X, nm in pieces:
            if c[v] and all(rem[u] >= c[u] for u in c):
                chosen.append((X, nm))
                if rec(rem - c, chosen): return True
                chosen.pop()
        return False
    rec(Counter(Qc), [])
    return out
def balanced(cov, half):
    sizes = [len(X) for X, nm in cov]
    for mask in range(1 << len(sizes)):
        if sum(s for i, s in enumerate(sizes) if mask >> i & 1) == half: return mask
    return None
if __name__ == "__main__":
    N = int(sys.argv[1])
    for a in range(1, N):
        for b in range(a+1, N+1):
            Qc = Counter(P(a) + P(b)); L = library(b, Qc)
            sol = None
            for cov in covers(Qc, L):
                mk = balanced(cov, a + b)
                if mk is not None:
                    sol = ([nm for i, (X, nm) in enumerate(cov) if mk >> i & 1], [nm for i, (X, nm) in enumerate(cov) if not mk >> i & 1]); break
            print(a, b, sol, flush=True)
