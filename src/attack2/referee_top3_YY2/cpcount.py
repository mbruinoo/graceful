#!/usr/bin/env python3
"""#CP(m,0): permutations sigma of [1,2m+1] whose sums i+sigma(i) are exactly [m+2,3m+2]. Brute force."""
import sys
sys.dont_write_bytecode = True
from itertools import permutations
for m in range(1, int(sys.argv[1]) + 1):
    n = 2*m+1
    target = set(range(m+2, 3*m+3))
    c = sum(1 for s in permutations(range(1, n+1)) if {i+1+s[i] for i in range(n)} == target)
    print(m, c, c*c)
