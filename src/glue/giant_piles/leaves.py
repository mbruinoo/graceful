#!/usr/bin/env python3
"""Row 'leaves' of section 8, for all small cases: a way v = x0..x(L-1) = z, both piles next to z, k_j leaves at x0, x2, x4, ... (v has at least one).
Three formulas by hand, no search. Prints the smallest pile size from which nothing fails.    usage: leaves.py Lmax pilemax"""
import sys, random, itertools
from three import Tree, test
from two import rows, leaves_row
Lm, B = int(sys.argv[1]), int(sys.argv[2]); tot = 0; worst = {}
for L in range(3, Lm+1, 2):
    tops = list(range(0, L-1, 2))
    for ks in itertools.product(range(3), repeat=len(tops)):
        if not ks[0] or L > 7 and sum(ks) > 2: continue
        E = [(i, i+1) for i in range(L)]+[(L-1, L+1)]; n = L+2
        for x, k in zip(tops, ks):
            for _ in range(k): E.append((x, n)); n += 1
        for a in range(1, B+1):
            for b in range(1, B+1):
                t = Tree(n, E, {L: a, L+1: b}, 0); tot += 1
                try: f, lv = leaves_row(t, list(range(L+1)), None); test(t, f, lv)
                except (AssertionError, StopIteration): worst[L] = max(worst.get(L, 0), min(a, b))
print('leaves.py:', tot, 'trees, L = 3 to', Lm, ', piles 1 to', B, '; a formula fails only if the smaller pile has at most', worst, 'leaves')
