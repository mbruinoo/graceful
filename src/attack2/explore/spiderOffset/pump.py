"""Spiral deals and the pumping lemma.

A *spiral deal* of the spider S(L,T) (long leg of length L plus legs T) is a valid deal (centre 0, labels
0..m once each, lengths 1..m once each, lengths strictly decreasing outward on every leg) in which the long
leg is the canonical zigzag ("spiral") of its own label set X = {0..m} minus the T-labels:
    x_0=0, x_N, x_1, x_{N-1}, x_2, ...      (X sorted as x_0 < x_1 < ... < x_N)
and the two middle elements of X are consecutive integers (no "core hole").

Pumping: a set G of gaps (gap g = the slot between labels g and g+1; g = m is the slot above the top).
Insert one new label into each gap of G.  T-labels move with their gaps, the long leg is re-spiralled.
check_pump verifies the hypotheses of the Pumping Lemma (README of this folder / report).
"""
import itertools, sys

def spiral(X):
    X = sorted(X); out = []; i, j = 0, len(X) - 1; lo = True
    while i <= j:
        if lo: out.append(X[i]); i += 1
        else: out.append(X[j]); j -= 1
        lo = not lo
    return out

def is_valid_deal(legs, m):
    """legs: list of label lists (without the centre).  Check definition directly."""
    labels = [0]; lens = []
    for leg in legs:
        prev = 0; last = None
        for x in leg:
            l = abs(x - prev)
            if last is not None and not l < last: return False
            lens.append(l); labels.append(x); last = l; prev = x
    return sorted(labels) == list(range(m + 1)) and sorted(lens) == list(range(1, m + 1))

def deal_from_T(Tlegs, m):
    """Tlegs: list of label lists.  Long leg = spiral of the complement."""
    H = set(x for leg in Tlegs for x in leg)
    X = [x for x in range(m + 1) if x not in H]
    sp = spiral(X)
    return sp[1:], X

def core_ok(X):
    n = len(X); a = X[(n - 1) // 2]; b = X[(n - 1) // 2 + 1] if n >= 2 else None
    # middle pair of the spiral = last two vertices of the zigzag
    sp = spiral(X); return len(sp) >= 2 and abs(sp[-1] - sp[-2]) == 1

def facing(X, m, H):
    """for each hole h: (facing label f(h), missing length)."""
    sp = spiral(X); res = {}
    lo = sorted(X)[: (len(X) + 1) // 2]; hi = sorted(X)[(len(X) + 1) // 2:]
    # walk the spiral: lengths and the holes skipped
    for h in H:
        if h < lo[-1]:  # low hole: j = number of low labels below h ; faces b_j = hi[-j]
            j = sum(1 for a in lo if a < h); f = hi[-j]
        else:           # high hole: j = number of high labels above h ; faces a_j
            j = sum(1 for b in hi if b > h); f = lo[j]
        res[h] = (f, abs(f - h))
    return res

def insert(Tlegs, m, G):
    """insert one new label in each gap of G; returns new Tlegs, new m, and the gap set G' for the next step:
    for every inserted label the gap just above it, except for an insertion into the meeting gap, which gets
    the new meeting gap (just above it if it became the top low label, just below it if it became the bottom
    high label)."""
    G = sorted(G)
    sp, X = deal_from_T(Tlegs, m)
    A = sorted(X)[(len(X) + 1) // 2 - 1]            # max Lo: the meeting gap is gap A
    def phi(x): return x + sum(1 for g in G if g < x)
    newT = [[phi(x) for x in leg] for leg in Tlegs]
    m2 = m + len(G)
    sp2, X2 = deal_from_T(newT, m2)
    A2 = sorted(X2)[(len(X2) + 1) // 2 - 1]
    newG = []
    for i, g in enumerate(G):
        y = g + 1 + i                                    # the label inserted into gap g
        if g == A: newG.append(A2)                       # the new meeting gap
        else: newG.append(y)                             # the gap just above y
    return newT, m2, newG

def check_pump(Tlegs, m, G):
    """Hypotheses of the pumping lemma.  Returns (ok, reason)."""
    sp, X = deal_from_T(Tlegs, m)
    if not is_valid_deal([sp] + Tlegs, m): return False, "not a valid deal"
    if not core_ok(X): return False, "core hole"
    H = [x for leg in Tlegs for x in leg]
    fc = facing(X, m, H)
    lo = sorted(X)[: (len(X) + 1) // 2]; A = lo[-1]  # meeting gap = gap A
    cnt = lambda u, v: sum(1 for g in G if min(u, v) <= g < max(u, v))
    # global balance
    if sum(1 for g in G if g < A) != sum(1 for g in G if g > A): return False, "global balance"
    for h in H:
        f, mis = fc[h]
        if h < A:
            if sum(1 for g in G if g < h) != sum(1 for g in G if g >= f): return False, "balance low %d" % h
        else:
            if sum(1 for g in G if g >= h) != sum(1 for g in G if g < f): return False, "balance high %d" % h
    bymiss = {fc[h][1]: h for h in H}
    for leg in Tlegs:
        prev = 0; lastc = None
        for x in leg:
            h = bymiss[abs(x - prev)]
            c = cnt(prev, x)
            if c != cnt(h, fc[h][0]): return False, "count edge %d-%d" % (prev, x)
            if lastc is not None and c > lastc: return False, "monotone"
            lastc = c; prev = x
    return True, "ok"

if __name__ == "__main__":
    pass
