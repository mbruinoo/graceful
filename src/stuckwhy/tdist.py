"""For double peels of stuck lines: distribution of (t, [short bracket over long slot], [long bracket misses short slot]),
t = middle brackets on the long leaf's side ('1' over the long leaf's slot) + '02' blocks."""
import sys, re
from collections import Counter
from lines import *
from excess import leafinfo
for m in range(5, int(sys.argv[1])+1):
    C = Counter()
    for br in lines(m):
        if single_peels(br, m): continue
        E = {i[0]: i for i in leafinfo(br, m)}
        for (p, q) in double_peels(br, m):
            x1, x2 = (p, q) if E[p][1] < E[q][1] else (q, p)
            d1, d2 = E[x1][1], E[x2][1]
            over = lambda k, x: br[k][0] < x < br[k][1]
            word = ''.join(str(over(k,x1)+over(k,x2)) for k in range(d1, d2-1))
            t = sum(1 for k in range(d1, d2-1) if word[k-d1]=='1' and over(k,x2)) + word.count('02')
            C[(min(t,3), int(over(d1-1, x2)), int(not over(d2-1, x1)))] += 1
    print(m, sorted(C.items()))
