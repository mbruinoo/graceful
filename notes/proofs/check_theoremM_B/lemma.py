#!/usr/bin/env python3
"""The free-shift lemma (theoremM_B.md, section 2), both directions of Q, smallest m first.
W is any set of q0..qm holding qm; a node of Q that is not in W has degree >= 3 (so a spare); a node of W has
degree 2 or 4 (every pattern).  The sum is counted from the numbers, for N of the parity |W|+1."""
import itertools
cases = odd = 0
for m in range(0, 11):
    for deg in itertools.product((2, 3, 4), repeat=m + 1):
        if deg[m] == 3: continue
        W = [i for i in range(m + 1) if deg[i] % 2 == 0]; N = 1000 + len(W) + 1
        for first in (0, 1):                                  # q0 on left 0, or on right 0
            def total(k):
                s = 0
                for i in W:
                    a = i // 2 + (1 if k and i >= k and (i - k) % 2 == 0 else 0)
                    s += a if i % 2 == first else N - a
                return s % 2
            cases += 1
            if total(0) == 0: continue
            odd += 1
            good = [k for k in range(1, m + 1) if (k == 1 or deg[k - 1] >= 3) and sum(i >= k and (i - k) % 2 == 0 for i in W) % 2]
            assert good and all(total(k) == 0 for k in good), (deg, first)
print(f'free-shift lemma: {cases} patterns with m <= 10, {odd} with odd sum; a shift exists in each and makes the sum even')
