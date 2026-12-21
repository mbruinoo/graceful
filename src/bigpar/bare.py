# bare.py FILES (fam32 output): for each kind of failure, trees by the length of their longest bare path (edges in a row through dots with one child, down to a leaf or a fork)
import sys
from collections import Counter
from fwd import parse
U, L, Z, A = Counter(), Counter(), Counter(), Counter(); ex = {}; seen = set()
for f in sys.argv[1:]:
    for l in open(f):
        w = l.split()
        if 'CAPPED' in l or w[0] in seen or len(w) < 19: continue
        seen.add(w[0]); P = parse(w[0]); n = len(P)
        if n != int(w[2]): continue
        k = [0] * n
        for x in P[1:]: k[x] += 1
        run = [0] * n; best = 0
        for x in range(1, n): run[x] = (run[P[x]] if P[x] > 0 and k[P[x]] == 1 else 0) + 1; best = max(best, run[x])
        A[best] += 1
        for C, bad in ((U, w[6] == '0'), (L, int(w[18]) < int(w[16]) - 1), (Z, w[4] == '0')):
            if bad:
                C[best] += 1; q = (id(C), best)
                if q not in ex or n < ex[q][0]: ex[q] = (n, w[0])
print('trees decided, by longest bare path', sorted(A.items()))
for name, C in (('no universal line', U), ('LAST fails', L), ('no line at all', Z)):
    print(name, sorted(C.items())); [print('    path', b, 'smallest', ex[(id(C), b)]) for b in sorted(C)[:3]]
