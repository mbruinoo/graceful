#!/usr/bin/env python3
"""SPLIT FATTENING (Theorem A of the report).
   A deal is a list of legs; a leg is a list of signed numbers (+w up, -w down), |w| strictly decreasing.
   Input: a deal S on m edges; a partition of W = [-m, m] into SYMMETRIC SELF-SIMILAR blocks I_t, each with a
   permutation psi_t of I_t whose jumps psi_t(x) - x are exactly the elements of I_t; for each block a deal T_t,
   all T_t on the same number n of edges.  Output: S's legs, plus for every block t and every i in I_t a copy of
   T_t whose vertex at depth j (label l in T_t) gets label k*l + psi_t^(j-1)(i), k = 2m+1.
   The numbers of the copy edge of number c are then k*c + (offset change), see the report.
   Functions: build(S, m, blocks) with blocks = [(I, psi_dict, T)], verify(deal), and block constructors."""
import random, sys
def labels_of(deal):
    out = []
    for leg in deal:
        x = 0; ls = []
        for w in leg: x += w; ls.append(x)
        out.append(ls)
    return out
def verify(deal):
    """valid deal: numbers 1..M each once, strictly decreasing |w| along each leg, first move up, labels 1..M once."""
    M = sum(len(l) for l in deal)
    nums = sorted(abs(w) for l in deal for w in l)
    if nums != list(range(1, M + 1)): return False, 'numbers'
    for l in deal:
        if l[0] <= 0: return False, 'first move'
        for a, b in zip(l, l[1:]):
            if abs(b) >= abs(a): return False, 'not decreasing'
    labs = sorted(x for ls in labels_of(deal) for x in ls)
    if labs != list(range(1, M + 1)): return False, 'labels'
    return True, 'ok'
def build(S, m, blocks):
    k = 2 * m + 1
    out = [list(l) for l in S]
    for I, psi, T in blocks:
        TL = labels_of(T)
        for i in I:
            for leg, ls in zip(T, TL):
                prevlab = 0; e = i; newleg = []
                for j, lab in enumerate(ls):
                    if j > 0: e = psi[e]
                    newlab = k * lab + e
                    newleg.append(newlab - prevlab); prevlab = newlab
                out.append(newleg)
    return out
# ---- blocks ----
def block_interval(h):
    """[-h, h] with Theorem 13's delta: x -> -x-h (x <= 0), h+1-x (x > 0)."""
    return list(range(-h, h + 1)), {x: (-x - h if x <= 0 else h + 1 - x) for x in range(-h, h + 1)}
def block_zero():
    return [0], {0: 0}
def block_triple(a, b):
    """{+-a, +-b, +-(a+b)} with the 6-cycle a -> a+b -> b -> -a -> -(a+b) -> -b -> a."""
    c = a + b
    cyc = [a, c, b, -a, -c, -b]
    return cyc, {cyc[i]: cyc[(i + 1) % 6] for i in range(6)}
def jumps_ok(I, psi):
    return sorted(psi.values()) == sorted(I) and sorted(psi[x] - x for x in I) == sorted(I)
if __name__ == '__main__':
    # self-test on the 6-cycle and intervals
    for a in range(1, 8):
        for b in range(a + 1, 9):
            I, p = block_triple(a, b); assert jumps_ok(I, p)
    for h in range(0, 10):
        I, p = block_interval(h); assert jumps_ok(I, p)
    print('blocks ok')
