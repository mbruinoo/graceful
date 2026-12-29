# coarse scan.  w at height h = bottom * q**(h-1) (q=1 equal, q=1/3 shrinking upward); leaf = 10**12
from pos import *
L = 10**12
import sys
for q in (1, 2/3, 1/2, 1/3, 1/8):
    for r in (0.001, 0.01, 0.03, 0.1, 0.3):
        for mirror in (False, True):
            row = []
            for H in (2, 4, 6, 8, 12, 16, 24):
                ws = [0] + [max(int(r*L*q**(h-1)), 1) for h in range(1, H+1)]
                mu = max(ws[H]//20, 1)
                f, ng, big = stats(sym(H, L, ws), mu, mirror)
                row.append('%.3f/%d' % (f, ng))
            print('q %.2f  lowest w %g  mirror %d : %s' % (q, r, mirror, '  '.join(row)), flush=True)
