# red.py N [J] [D]: every rooted tree on N dots with at least J (2) spares on v where every other non-leaf has at least D (2) children; "0 -1 a-b ..." lines
import sys
from functools import lru_cache
N = int(sys.argv[1]); J = int(sys.argv[2]) if len(sys.argv) > 2 else 2; D = int(sys.argv[3]) if len(sys.argv) > 3 else 2
@lru_cache(None)
def T(n): return ['()'] if n == 1 else ['(' + f + ')' for f in F(n - 1, n - 1, D)] if n > D else []
@lru_cache(None)
def F(n, big, least):       # forests on n dots, branches of size at most big, at least `least` branches
    if n == 0: return [''] if least <= 0 else []
    if big == 0 or n < least: return []
    out = []
    from itertools import combinations_with_replacement as cw
    t = T(big)
    for k in range(n // big + 1):
        if k and not t: break
        rest = F(n - k * big, big - 1, least - k)
        if rest:
            for c in cw(t, k): out += [''.join(c) + r for r in rest]
    return out
for f in F(N - 1 - J, N - 1 - J, 0):
    t = '(' + '()' * J + f + ')'; st = []; E = []; i = 0
    for ch in t:
        if ch == '(':
            if st: E.append('%d-%d' % (st[-1], i))
            st.append(i); i += 1
        else: st.pop()
    print(0, -1, ' '.join(E))
