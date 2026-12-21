# freeend.py N K: every spider with K bare legs on N dots, seen from every dot (one of each kind): "id bracket-string"; fam32 then counts lines with that dot on slot 0
import sys
from br import br
N, K = int(sys.argv[1]), int(sys.argv[2])
def parts(n, k, lo=1):
    if k == 1: yield (n,); return
    for a in range(lo, n // k + 1):
        for r in parts(n - a, k - 1, a): yield (a,) + r
for p in parts(N - 1, K):
    E = []; n = 1; roots = [0]
    for i, a in enumerate(p):
        prev = 0
        for _ in range(a):
            E.append((prev, n)); prev = n
            if i == 0 or p[i] != p[i - 1]: roots.append(n)
            n += 1
    for v in roots: print('S' + str(p).replace(' ', ''), br(v, E))
