# hosts.py nmax : every diagram with a gap under all arcs, 2..nmax nodes, v = the node on 0, every q at depth 0 or 1 (q = v too), nest of K = 1..5 legs:
# graceful, v on 0; and for EVERY leaf y of the host: y comes off afterwards  <=>  it came off before, y is not q, and y is not strictly between q and the gap.
from core import *
import sys
from itertools import product
def diagrams(n):
    for c in range(1, n):
        ch = [[(i, i+d) for i in range(n-d) if i < c <= i+d] for d in range(n-1, 0, -1)]
        for E in product(*ch):
            s = {i: i for i in range(n)}
            if len({x for e in E for x in e}) == n and graceful(E, s): yield list(E), s
H = F = bad = tipbad = plain = between = 0
for n in range(2, int(sys.argv[1])+1):
    for E, s in diagrams(n):
        H += 1; c = cut(E, s); lv = leaves(E, s); al = {y: alone(E, s, y) for y in lv}
        for q in s:
            t = depth(E, s, q)
            if t > 1: continue
            for K in range(1, 6):
                G, r, new = fill(E, s, q, nest(K, t)); F += 1; bad += not (graceful(G, r) and r[0] == 0)
                for y in lv:
                    if y == q: plain += al[y]; continue
                    btw = s[q] < s[y] < c or c <= s[y] < s[q]; between += btw and al[y]
                    tipbad += alone(G, r, y) != (al[y] and not btw)
print('hosts', H, 'fillings', F, 'wrong', bad, '| tip rule wrong', tipbad, '| good tips lost because y = q:', plain, ', because between:', between)
