#!/usr/bin/env python3
"""Block-level lift (frame Phi): a top block in rank form with first labels = top k ranks, odd tips = the next
O ranks [k+1,R], valleys V inside [1, k-m], and E >= m.   Representation: (m, sigma, tip) with
sigma: source rank x in [1,k] -> first-label rank in [R+1,R+k];  tip: valley -> tip rank.
lift(B) gives a block in the same frame at offset 2R+m-1 with E-m unchanged."""
import sys
sys.dont_write_bytecode = True
from family import dbl, check

def to_legs(m, sigma, tip):
    legs = []
    for x in sorted(sigma):
        if x in tip: legs.append((sigma[x] + m, x + m, tip[x] + m))
        else: legs.append((sigma[x] + m, x + m))
    return legs

def in_frame(m, sigma, tip):
    k = len(sigma); O = len(tip); R = k + O; E = k - O
    return (sorted(sigma) == list(range(1, k+1)) and sorted(sigma.values()) == list(range(R+1, R+k+1))
            and sorted(tip.values()) == list(range(k+1, R+1)) and all(v <= k - m for v in tip) and E >= m)

def lift(m1, sig1, tip1):
    k1 = len(sig1); O1 = len(tip1); R1 = k1 + O1
    m = 2*R1 + m1 - 1; p = m - m1; c = R1 + m1
    O = O1 + c; k = k1 + 3*R1 + m1 - 1; R = k + O
    assert k == k1 + p + c
    sig = {x: sig1[x] - R1 + R for x in sig1}
    for y in range(1, p + 1): sig[k1 + y] = R + k - p + dbl(y, p)
    for j in range(1, c + 1): sig[k1 + p + j] = R + k1 + c + 1 - j
    tip = {v: tip1[v] - R1 + R for v in tip1}
    a = k - m - c
    for i in range(1, c + 1):
        v = a + i
        assert v not in tip, "comb valley hits an inner valley"
        tip[v] = k + c + 1 - i
    return m, sig, tip

def from_legs(m, legs):
    sig, tip = {}, {}
    for L in legs:
        x = L[1] - m; sig[x] = L[0] - m
        if len(L) == 3: tip[x] = L[2] - m
    return sig, tip

if __name__ == "__main__":
    # Pell base: m=3 block from family E=O (n=3)
    from family import block
    m = 3; sig, tip = from_legs(m, block(3, 3))
    print("base in frame:", in_frame(m, sig, tip))
    for _ in range(4):
        m, sig, tip = lift(m, sig, tip)
        L = to_legs(m, sig, tip); E = len(sig) - len(tip)
        print(m, E, len(tip), check(m, L), in_frame(m, sig, tip))
