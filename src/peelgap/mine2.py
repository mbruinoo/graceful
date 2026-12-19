"""Further candidates. Per tree: most dots one line serves (any sorted gap), best line serving all leaves?,
which dots can never be served at inner gaps. Usage: python3 mine2.py M"""
import sys
from collections import Counter
from peelgap import trees, sorted_gaps, served_by_rule, lines
M = int(sys.argv[1])
for n in range(4, M+1):
    worst = (n+1, None); L = 0; Lex = None; ratio = Counter(); Lbad = 0; Pbad = 0; Pex = None
    for T, adj, order, par, E in trees(n):
        leaves = [v for v in range(n) if len(adj[v]) == 1]; lm = sum(1 << v for v in leaves)
        best = 0; hasL = False; hasP = False
        for lab in lines(n, adj, order, par):
            sg = sorted_gaps(n, lab, E)
            m = 0
            for g, v in served_by_rule(n, lab, E, sg): m |= 1 << v
            best = max(best, bin(m).count("1"))
            if m & lm == lm: hasL = True
            # P: a line serving all dots of degree >= 3 (branch dots)
            br = sum(1 << v for v in range(n) if len(adj[v]) >= 3)
            if m & br == br: hasP = True
        ratio[best] += 1
        if best < worst[0]: worst = (best, sorted(E))
        if not hasL:
            Lbad += 1; Lex = Lex or sorted(E)
        if not hasP:
            Pbad += 1; Pex = Pex or sorted(E)
    print("n=%d most dots one line serves, worst tree serves %d of %d (%s); trees with no line serving all leaves: %d %s; no line serving all branch dots: %d %s" % (n, worst[0], n, worst[1], Lbad, Lex, Pbad, Pex), flush=True)
