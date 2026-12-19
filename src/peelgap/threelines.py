"""Trees on n dots needing 3 lines to serve all dots. Usage: python3 threelines.py n"""
import sys
from peelgap import trees, sorted_gaps, served_by_rule, lines
from mine import mincover
n = int(sys.argv[1])
for T, adj, order, par, E in trees(n):
    ms = set()
    for lab in lines(n, adj, order, par):
        m = 0
        for g, v in served_by_rule(n, lab, E, sorted_gaps(n, lab, E)): m |= 1 << v
        ms.add(m)
    if mincover(list(ms), (1 << n) - 1) == 3: print(sorted(E))
