#!/usr/bin/env python3
"""Closure of spider leg multisets under the proved composition steps.
   Bases: the empty spider, single paths {L}, (optionally extra base families).
   Steps:  LEAF     X -> X + {1}                               (Lemma 6)
           FATTEN   S, T -> S + (2|S|+1) T                      (Theorem 13; stacking = T a path)
   A spider is a sorted tuple of leg lengths (descending); |X| = number of edges.
   Usage: closure.py MMAX [base ...]    base in: len2 len3 (equal legs of length 2 / 3, every number of legs)
   Prints, for each m (edges), how many spiders with >=3 legs are reached, and lists the unreached ones
   with all legs >= 2 (UNREACHED lines).  Also writes closure_<MMAX>.txt with every reached multiset."""
import sys
def parts(n, mx=None):
    if mx is None: mx = n
    if n == 0: yield (); return
    for x in range(min(n, mx), 0, -1):
        for p in parts(n - x, x): yield (x,) + p
def add(a, b): return tuple(sorted(a + b, reverse=True))
def closure(MMAX, extra=()):
    R = {()}
    for L in range(1, MMAX + 1): R.add((L,))
    for fam in extra:
        for k in range(1, MMAX + 1):
            if fam == 'len2' and 2 * k <= MMAX: R.add((2,) * k)
            if fam == 'len3' and 3 * k <= MMAX: R.add((3,) * k)
    changed = True
    while changed:
        changed = False
        cur = sorted(R, key=sum)
        new = set()
        for S in cur:
            m = sum(S)
            if m + 1 <= MMAX: new.add(add(S, (1,)))
            k = 2 * m + 1
            for T in cur:
                n = sum(T)
                if n == 0: continue
                if m + k * n > MMAX: break
                new.add(add(S, T * k))
        if not new <= R:
            R |= new; changed = True
    return R
if __name__ == '__main__':
    MMAX = int(sys.argv[1]); extra = sys.argv[2:]
    R = closure(MMAX, extra)
    tot3 = 0; reach3 = 0
    with open('closure_%d%s.txt' % (MMAX, ''.join('_' + e for e in extra)), 'w') as f:
        for X in sorted(R, key=lambda x: (sum(x), x)): f.write('%d: %s\n' % (sum(X), ' '.join(map(str, X))))
    for m in range(1, MMAX + 1):
        ps = [p for p in parts(m) if len(p) >= 3]
        r = [p for p in ps if p in R]
        nol = [p for p in ps if 1 not in p]
        rn = [p for p in nol if p in R]
        tot3 += len(ps); reach3 += len(r)
        print('m=%2d  spiders(>=3 legs)=%5d reached=%4d | no leg of length 1: %4d reached=%3d %s' % (m, len(ps), len(r), len(nol), len(rn), ' '.join('(' + ','.join(map(str, p)) + ')' for p in rn)))
    print('total spiders with >=3 legs, m<=%d: %d, reached %d' % (MMAX, tot3, reach3))
