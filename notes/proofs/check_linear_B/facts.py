"""Numbers and small lemmas of linear_B_31dec.md. Standard library only."""
from math import log, ceil, comb, floor, isqrt
import itertools
def groups(k, m=2):
    if k == 1: yield []; return
    for d in range(m, k+1):
        if k % d == 0:
            for r in groups(k//d, d):
                if all(x % d == 0 for x in r): yield [d]+r
bad = 0
def check(c, msg):
    global bad
    if not c: bad += 1; print("FAIL", msg)

# 1. sums of j distinct elements, all abelian groups of order 10..48
ng = 0
for k in range(10, 49):
    for G in groups(k):
        ng += 1
        els = list(itertools.product(*[range(d) for d in G]))
        ix = {e:i for i,e in enumerate(els)}
        add = [[ix[tuple((a+b)%d for a,b,d in zip(x,y,G))] for y in els] for x in els]
        S = [set() for _ in range(k+1)]; S[0].add(0)
        for a in range(k):
            for j in range(a+1, 0, -1):
                S[j] |= {add[s][a] for s in S[j-1]}
        for j in range(1, k):
            if j in (2, k-2): check(len(S[j]) >= k-1, (G, j))
            else: check(len(S[j]) == k, (G, j))
print("subset sums:", ng, "groups")
# the two hand inequalities behind it
for k in range(10, 401):
    for o in range(2, k+1):
        if k % o: continue
        for j in range(3, k-2):
            if j % o: continue
            h, m = k//o, j//o
            K, r = k-h, j-m
            check(2 <= r <= K-2 and comb(K, r) > k-1 and comb(k, j) >= comb(h, m)*comb(K, r), (k, o, j))
# some one of n, n-1 mod k is outside {0,2,k-2}
for k in range(10, 500):
    check(all(any(x % k not in (0, 2, k-2) for x in (n, n-1)) for n in range(k)), k)

# 2. the theorem is empty unless floor(k/ln k) > 10^6
k = 2
while k/log(k) < 10**6 + 1 if k > 2 else True: k = 2*k if k < 2**20 else k + 1000
while floor((k-1)/log(k-1)) > 10**6: k -= 1
kmin = k
print("first k with floor(k/ln k) > 10^6:", kmin)

# 3. lambda <= 5 ln k from there on, with the worst kappa left after case i >= Wk
def W(k):
    g = floor(log(k, 2)); L = log(32) + 4*log(k)
    return ceil(max(4e5*L, 400*g*log(16*g*k**4)))
def lam_ok(k):
    kap = 1000*W(k) + 1; M0 = 2*kap + 4
    lam = 2*ceil(log(M0*k, 5)) + 4
    return 100*lam <= 500*log(k) and M0 <= k*k
for k in [kmin + t for t in range(0, 20000)] + [int(kmin*1.01**t) for t in range(3000)]:
    check(lam_ok(k), ("lambda", k))
# union bound
check(4*kmin**(1 - 10**6/720000) < 1, "union")

# 4. examples in the file
k = 10**8; t = floor(k/log(k)); i = ceil(2*10**6*log(k))
Q = i*min(t, k//1) if False else i*t
check(t >= 500*log(k) and Q >= 10**6*(i+k) and i < W(k)*k and Q < 5*W(k)*k and i*(t+1) < (W(k)*k+4)*k, "covered example")
print("covered example: k=10^8, t =", t, "i =", i, "Q/(10^6(i+k)) = %.3f" % (Q/(10**6*(i+k))), "5Wk/Q = %.0f" % (5*W(k)*k/Q))
def sq(k, C): r = isqrt(k); return C*r*r >= 10**6*(C*r + k) and r >= 500*log(k) and r <= k/log(k)
check(sq(4*10**12, 2*10**6), "sqrt family")
check(not sq(4*10**12, 10**6), "control: C=10^6 must fail")
check(not sq(10**12, 2*10**6), "control: k=10^12 with C=2*10^6 must fail")
print("FACTS", "PASSED" if not bad else "FAILED %d" % bad)
import sys; sys.exit(bad > 0)
