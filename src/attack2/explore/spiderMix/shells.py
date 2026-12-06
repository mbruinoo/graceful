#!/usr/bin/env python3
"""Which shells  Sh(h, m) = {x : h < |x| <= m}  are self-similar (some permutation of the set has jumps = the set)?
   Usage: shells.py MMAX"""
import sys
from selfsim import selfsim
MMAX = int(sys.argv[1])
for m in range(1, MMAX + 1):
    row = []
    for h in range(0, m):
        I = [x for x in range(-m, m + 1) if h < abs(x) <= m]
        row.append('h=%d:%s' % (h, 'Y' if selfsim(I) else '-'))
    print('m=%2d  ' % m + ' '.join(row)); sys.stdout.flush()
