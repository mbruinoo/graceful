#!/usr/bin/env python3
"""Self-similar offset blocks.  A finite set I of integers is SELF-SIMILAR if some permutation psi of I has
   jump multiset {psi(x) - x : x in I} equal to I (each element of I occurs once as a jump).
   Prints all self-similar subsets I of [-m, m] (for m <= MMAX), and the partitions of [-m, m] into
   self-similar blocks.   Usage: selfsim.py MMAX"""
import sys, itertools
def selfsim(I):
    I = sorted(I); S = set(I); n = len(I)
    img = {}; usedimg = set(); usedj = set()
    order = sorted(I, key=lambda x: -abs(x))
    def rec(t):
        if t == n: return dict(img)
        x = order[t]
        for j in I:
            if j in usedj: continue
            y = x + j
            if y in S and y not in usedimg:
                img[x] = y; usedimg.add(y); usedj.add(j)
                r = rec(t + 1)
                if r: return r
                del img[x]; usedimg.discard(y); usedj.discard(j)
        return None
    return rec(0)
if __name__ == '__main__':
    MMAX = int(sys.argv[1])
    for m in range(1, MMAX + 1):
        W = list(range(-m, m + 1))
        good = []
        for r in range(1, len(W) + 1):
            for I in itertools.combinations(W, r):
                if sum(I) != 0: continue
                if selfsim(I): good.append(I)
        no0 = [I for I in good if 0 not in I]
        print('m=%d: %d self-similar subsets of [-m,m]; without 0: %s' % (m, len(good), no0[:12]))
