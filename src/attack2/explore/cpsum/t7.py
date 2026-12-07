from template import apply, ok
from minpieces import pieces
from slide import params
tpl = (7, (5, 3, 2, 6, 1, 4, 0), (2, 5), (3, 1, 0, 6), (4,))
import sys
for n in range(int(sys.argv[1]), int(sys.argv[2])+1):
    for q in range(2, (n+1)//2+1):
        Q, e, r, p = params(q)
        if n >= p + r: continue
        s = apply(tpl, n, q)
        h = n - q; ss = n + 1 - 2*q
        if s is None or not ok(s, n, q): print(n, q, "h", h, "s", ss, "NONE"); continue
        print(n, q, "h", h, "s", ss, "Q", Q, "e", e, ' '.join(f"[{a},{b}]{d:+d}" for a, b, d in pieces(s)))
