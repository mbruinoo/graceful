"""Explicit-rule test for spiders: centre c = L_0; legs sorted longest first; round d holds the legs of
length >= d in one block of consecutive times; inside the block the legs go in order 1..k_d
(odd rounds) or reversed (even rounds), or other patterns.  Checks the result is a sum-game labelling.
Usage: python3 spiderrr.py Nmax"""
import sys
def parts(n, mx=None):
    if mx is None: mx = n
    if n == 0: yield []; return
    for a in range(min(n, mx), 0, -1):
        for r in parts(n - a, a): yield [a] + r
def build(legs, pat):
    k = len(legs); L = {0}; R = set(); t = 0; last = {}  # last[i] = label of current end of leg i
    D = max(legs)
    for d in range(1, D + 1):
        act = [i for i in range(k) if legs[i] >= d]
        order = pat(d, act)
        for i in order:
            side = 'R' if d % 2 == 1 else 'L'
            par = 0 if d == 1 else last[i]
            lab = t - par
            S = R if side == 'R' else L
            if lab < 0 or lab in S: return False
            S.add(lab); last[i] = lab; t += 1
    return True
pats = {
 'id/rev': lambda d, a: a if d % 2 else a[::-1],
 'rev/id': lambda d, a: a[::-1] if d % 2 else a,
 'id': lambda d, a: a,
 'rot': lambda d, a: a[(d-1) % len(a):] + a[:(d-1) % len(a)],
}
N = int(sys.argv[1])
for name, p in pats.items():
    first = None; tot = ok = 0
    for n in range(3, N + 1):
        for legs in parts(n - 1):
            if len(legs) < 2: continue
            tot += 1
            # legs sorted longest first; also try shortest first
            good = build(legs, p) or build(legs[::-1], p)
            ok += good
            if not good and first is None: first = legs
    print(f"{name}: {ok}/{tot} spiders with n <= {N}; first failure {first}")
