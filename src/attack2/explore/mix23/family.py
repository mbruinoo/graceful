#!/usr/bin/env python3
"""Explicit top blocks with n legs of length 2 and n legs of length 3 at offset m,
for every m >= 1 and every n with 7n >= 6m+3 and n <= m  (family 'Rot3', see REPORT.md).

Ranks r = label - m.  p = 4n-2m-1, mu = 4n-3m-1.
  pi  : permutation of [1,n] with distinct sums i+pi(i) in a window (rotation for n odd, CP(h,1) for n even)
  odd leg i (i=1..n):  valley v_i = i + pi(i) + mu - n - 1,  tip 2n + i,  first label rho(v_i)
  even legs: tips = [1,p] \\ V  (first label rho(x)),  and [p+1, 2n]  (first label rho3(x))
  rho  : [1,p]    -> [5n-p+1, 5n],  rho(x)  = 5n-p + (2x mod p)        (representative in [1,p])
  rho3 : [p+1,2n] -> [3n+1, 5n-p], rho3(p+x) = 3n + (2x mod q), q = 2n-p
Checker is independent: from the definition (labels and lengths both exactly m+1..m+N, lengths decreasing)."""
import sys
sys.dont_write_bytecode = True


def dbl(x, p):
    """x in [1,p], p odd: 2x mod p with representative in [1,p]."""
    y = (2 * x) % p
    return p if y == 0 else y


def sumperm(n):
    """permutation pi of 1..n (dict) with distinct sums; n odd: sums = [(n+3)/2,(3n+1)/2];
    n even: sums = [n/2+1, 3n/2+1] minus {n+1}  (CP(h,0) rotation / CP(h,1), README section 15, topblock3/REPORT.md)."""
    pi = {}
    if n % 2 == 1:
        h = (n - 1) // 2
        for i in range(1, n + 1):
            pi[i] = i + h + 1 if i <= h else i - h
    else:
        h = n // 2
        if h % 2 == 0:
            P = h // 2
            for i in range(1, n + 1):
                if i <= P: pi[i] = i + 2 * P
                elif i == P + 1: pi[i] = P
                elif i <= 2 * P + 1: pi[i] = i + 2 * P - 1
                elif i <= 3 * P: pi[i] = i - 2 * P - 1
                else: pi[i] = i - 2 * P
        else:
            P = (h - 1) // 2
            for i in range(1, n + 1):
                if i <= P: pi[i] = i + 2 * P + 1
                elif i == P + 1: pi[i] = P + 1
                elif i <= 2 * P + 2: pi[i] = i + 2 * P
                elif i <= 3 * P + 2: pi[i] = i - 2 * P - 2
                else: pi[i] = i - 2 * P - 1
    return pi


def block(m, n):
    p = 4 * n - 2 * m - 1
    mu = 4 * n - 3 * m - 1
    q = 2 * n - p
    pi = sumperm(n)
    rho = lambda x: 5 * n - p + dbl(x, p)
    rho3 = lambda x: 3 * n + dbl(x - p, q)
    V = [i + pi[i] + mu - n - 1 for i in range(1, n + 1)]
    legs = []
    for i in range(1, n + 1):
        v = V[i - 1]
        legs.append((rho(v) + m, v + m, 2 * n + i + m))
    Vs = set(V)
    for x in range(1, p + 1):
        if x not in Vs:
            legs.append((rho(x) + m, x + m))
    for x in range(p + 1, 2 * n + 1):
        legs.append((rho3(x) + m, x + m))
    return legs


def check(m, legs):
    labs, lens = [], []
    for leg in legs:
        prev, pl = 0, None
        for x in leg:
            d = abs(x - prev)
            if pl is not None and d >= pl:
                return "not decreasing"
            labs.append(x); lens.append(d); prev, pl = x, d
    N = len(labs)
    want = list(range(m + 1, m + N + 1))
    if sorted(labs) != want: return "labels"
    if sorted(lens) != want: return "lengths"
    return None


if __name__ == "__main__":
    M = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    bad = cnt = 0
    for n in range(1, 200):  # sanity of sum permutations
        pi = sumperm(n); S = sorted(i + pi[i] for i in pi)
        assert sorted(pi.values()) == list(range(1, n + 1)) and len(set(S)) == n
    for m in range(1, M + 1):
        nmin = -(-(6 * m + 3) // 7)
        for n in range(nmin, m + 1):
            legs = block(m, n)
            ls = sorted(len(l) for l in legs)
            assert ls == [2] * n + [3] * n
            e = check(m, legs); cnt += 1
            if e: bad += 1; print("FAIL", m, n, e)
    print(f"checked {cnt} blocks (m <= {M}, all n with 7n >= 6m+3, n <= m), failures {bad}")
    print("example m=4:", block(4, 4))
