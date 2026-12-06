# Claim 1 (f): b2 = all odd numbers below 2J.  (i) With Theorem 22.8's hubs (even numbers in [J+1, 3J-1], J odd)
# -> infeasible (leaves 2 and 4 both need length J-1).  (ii) "More generally" (any hubs): test.
import sys
from m1model import solve, check_tree
TL = float(sys.argv[1]) if len(sys.argv) > 1 else 30
out = lambda *a: print(*a, flush=True)
R = range

def odd(m, V):
    J = len(V["b2"])
    for x in V["b2"]: m.AddModuloEquality(1, x, 2); m.Add(x <= 2 * J - 1)

def odd_hubs(m, V):
    odd(m, V); J = len(V["b2"])
    for x in V["b4"]: m.AddModuloEquality(0, x, 2); m.Add(x >= J + 1); m.Add(x <= 3 * J - 1)

def odd_leaf4(m, V):
    odd(m, V); J = len(V["b2"])
    for x in V["b4"]: m.Add(x != 4)   # cell 4 not a hub, so a leaf

out("== (f-i) 22.8 skeleton's b2 and hubs, odd J")
for J in R(3, 16, 2):
    name, st = solve(J, list(R(2 * J)), list(R(1, 3 * J + 1)), extra=odd_hubs, tl=TL)
    out(J, name, st)
out("== (f-ii) b2 = odd numbers < 2J, any hubs, (O) on; tree check of the found placement")
for J in R(3, 16):
    name, st = solve(J, list(R(2 * J)), list(R(1, 3 * J + 1)), extra=odd, tl=TL)
    if st:
        leaf4 = 4 in [x[4] for x in st]
        out(J, name, "tree ok", check_tree(J, st, 0), "cell 4 is a leaf:", leaf4, st)
    else: out(J, name)
out("== (f-iii) b2 = odd numbers < 2J and cell 4 a leaf")
for J in R(5, 16):
    name, st = solve(J, list(R(2 * J)), list(R(1, 3 * J + 1)), extra=odd_leaf4, tl=TL)
    out(J, name, ("tree ok %s" % check_tree(J, st, 0)) if st else "", st or "")
