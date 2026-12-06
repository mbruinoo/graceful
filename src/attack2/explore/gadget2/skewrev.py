# Splits Q(O) = Y1 + Y2 where Yi = (skew-shape JM) u R_{2k_i} u R_{2l_i}... (reversal blocks of even length).
import sys, itertools, subprocess, os
from collections import Counter
from splits import Q, halves, major
def R(k): return [k - 1 - 2*i for i in range(k)]
def ordjm(lists):
    if not lists: return []
    inp = "".join("%d %s\n" % (len(X), " ".join(map(str, X))) for X in lists)
    env = dict(os.environ); env["ORD"] = "1"
    out = subprocess.run(["./jm"], input=inp, capture_output=True, text=True, env=env).stdout.split("\n")
    return [o.startswith("YES") for o in out[:len(lists)]]
def decomps(Y, maxrev=2):
    """ways to write Y = rest + R_{2k1} + ... ; yield (rest, ks)"""
    c = Counter(Y); top = max(abs(v) for v in Y)
    def rec(c, ks, mink):
        yield c, ks
        if len(ks) >= maxrev: return
        for k in range(mink, top + 2):
            r = Counter(R(2*k))
            if all(c[v] >= r[v] for v in r):
                yield from rec(c - r, ks + [2*k], k)
    yield from rec(c, [], 1)
if __name__ == "__main__":
    N = int(sys.argv[1]); maxrev = int(sys.argv[2])
    for a in range(1, N):
        for b in range(a+2, N+1):
            q = Q((a, b)); found = None
            for Y1, Y2 in halves(q):
                A = sorted(Y1.elements()); B = sorted(Y2.elements())
                if A > B: continue
                da = [(sorted(r.elements()), ks) for r, ks in decomps(A, maxrev)]
                db = [(sorted(r.elements()), ks) for r, ks in decomps(B, maxrev)]
                okA = ordjm([r for r, ks in da if r]) ; ia = iter(okA)
                ga = [(r, ks) for r, ks in da if (not r) or next(ia)]
                if not ga: continue
                okB = ordjm([r for r, ks in db if r]); ib = iter(okB)
                gb = [(r, ks) for r, ks in db if (not r) or next(ib)]
                if gb:
                    found = (ga[0], gb[0]); break
            print(a, b, found, flush=True)
