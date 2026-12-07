#!/usr/bin/env python3
"""Family 'Pell lift': ladder top blocks with E = m legs of length 2 and O legs of length 3 at the offsets
m = 3, 20, 119, 696, ... where m(m+1) = 2O(O-1)  (equality in the coin bound).

Q(w,u): a permutation tau of [1, w+u+1] whose differences tau(x) - x are exactly [0,w] u {-2,-4,...,-2u}.
Lift:   Q(w,u) -> Q(m,r) with m = 3w+4u+3, r = 2w+3u+2, P = w+u+1, p = 2w+4u+3, k = m+r+1:
          patch     [1,P]        -> [1,P]          by tau
          rotation  [P+1, P+p]   -> [k-p+1, k]     x = P+y  ->  k-p + (2y mod p)
          reversal  [P+p+1, k]   -> [P+1, P+2P]    P+p+j    ->  P+2P+1-j
Block (ranks, labels = m + rank), O = r+1, R = m+2O:
   odd legs  (R + sigma(v), v, R+1-v)  for v = 1..O     (valleys [1,O], tips [k+1,R] reversed)
   even legs (R + sigma(x), x)         for x = O+1..k
"""
import sys
sys.dont_write_bytecode = True
from family import dbl, check

def lift(tau, w, u):
    m, r = 3*w + 4*u + 3, 2*w + 3*u + 2
    P, p = w + u + 1, 2*w + 4*u + 3
    k = m + r + 1
    assert P + p + 2*P == k
    t = {}
    for x in range(1, P + 1): t[x] = tau[x]
    for y in range(1, p + 1): t[P + y] = k - p + dbl(y, p)
    for j in range(1, 2*P + 1): t[P + p + j] = 3*P + 1 - j
    return t, m, r

def qcheck(t, w, u):
    D = sorted(t[x] - x for x in t)
    return sorted(t.values()) == list(range(1, len(t) + 1)) and D == sorted(list(range(0, w + 1)) + [-2*j for j in range(1, u + 1)])

def block(t, m, r):
    O = r + 1; k = m + O; R = m + 2*O
    legs = [(R + t[v] + m, v + m, R + 1 - v + m) for v in range(1, O + 1)]
    legs += [(R + t[x] + m, x + m) for x in range(O + 1, k + 1)]
    return legs

if __name__ == "__main__":
    levels = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    t, w, u = {1: 1}, 0, 0
    for _ in range(levels):
        t, w, u = lift(t, w, u)
        assert qcheck(t, w, u)
        O = u + 1
        assert w*(w+1) == 2*O*(O-1)
        L = block(t, w, u)
        e = check(w, L)
        print(f"m={w} E={w} O={O} k={w+O} N={2*w+3*O}: Q ok, block {'OK' if e is None else e}")
    if levels >= 2:
        t, w, u = lift(lift({1: 1}, 0, 0)[0], 3, 2)
        print("m=20 block:", block(t, w, u))
