"""Which open triples (L = 1 mod 3, a, b >= 1, |a-b| odd or >= 4) the families of gen.py cover.
Usage: python3 coverage.py AMAX LMAX"""
import sys
from gen import chain_lines, is_open
def covered(a, b, L):
    return chain_lines(a, b, L) is not None or chain_lines(b, a, L) is not None
AM, LM = int(sys.argv[1]), int(sys.argv[2])
miss = {}
for L in range(1, LM + 1, 3):
    tot = cov = 0
    for a in range(1, AM + 1):
        for b in range(a, AM + 1):
            if not is_open(a, b, L): continue
            tot += 1
            if covered(a, b, L): cov += 1
            else: miss.setdefault(L, []).append((a, b))
    print("L=%d (mod 15: %d, d=%d): %d of %d open pairs a<=b covered; first missing: %s"
          % (L, L % 15, ((L - 1) // 3 + 1) // 2, cov, tot, miss.get(L, [])[:6]))
allm = sorted((a + b + L, a, b, L) for L in miss for a, b in miss[L])
print("smallest uncovered open triples (by dots):", [(a, b, L) for _, a, b, L in allm[:8]])
