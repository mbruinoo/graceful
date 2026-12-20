"""Period 3 for the spider with legs 2, 2, L (D(1,1) plus a path of L edges at w).
Fold line: B, A, odd path vertices p1,p3,... left to right with A's leaf a inserted at slot s,
then even path vertices descending, then w, b. Lengths: B-b n-1, B-w n-2, A-w n-3, then the leg zigzags
down through the remaining lengths except one, which the fold skips when its left run jumps over slot s.
The skipped length is (n-s) - s and must equal A-a = s-1, so n = 3s-1: n = L+5 = 2 mod 3, L = 0 mod 3.
This script builds the fold line for every L and s, tests gracefulness and single-peel reducibility."""
import sys
from functools import lru_cache
from lines import single_peels, remove, graceful, degrees
def fold(L, s):
    odd = [('p', i) for i in range(1, L+1, 2)]; even = [('p', i) for i in range(2, L+1, 2)][::-1]
    k = s - 2
    if k < 0 or k > len(odd): return None
    seq = ['B', 'A'] + odd[:k] + ['a'] + odd[k:] + even + ['w', 'b']
    pos = {v: i for i, v in enumerate(seq)}
    E = [('B','b'), ('B','w'), ('A','w'), ('A','a')] + ([('w', ('p',1))] if L else []) + [(('p',i),('p',i+1)) for i in range(1, L)]
    br = sorted((min(pos[u],pos[v]), max(pos[u],pos[v])) for u,v in E)
    br.sort(key=lambda t: t[1]-t[0])
    return br, len(seq)
def reducible(br, m, memo={}):
    key = (tuple(sorted(br)), m)
    if m == 2: return True
    if key in memo: return memo[key]
    out = False
    for x in single_peels(br, m):
        nb = remove(br, m, [x]); nb.sort(key=lambda t: t[1]-t[0])
        if reducible(nb, m-1): out = True; break
    memo[key] = out; return out
if __name__ == "__main__":
    for L in range(0, int(sys.argv[1])+1):
        n = L + 5; good = []
        for s in range(2, n):
            r = fold(L, s)
            if r and graceful(*r): good.append((s, reducible(*r)))
        print("L=%2d n=%2d n mod 3=%d  graceful fold slots s (reducible?): %s" % (L, n, n % 3, good))
