"""tocheck.py -- rerun walkany on stdin lobsters and count per-gap DFS budget timeouts (must be 0
for a NONE to mean 'no walk in this seed class')."""
import sys, ast, walkany as W, lob as LB
for line in sys.stdin:
    b, a = ast.literal_eval(line); lob = LB.Lobster(b, a)
    to = found = 0
    for lb, blocks, zs in W.seeds(lob):
        P, lab, _ = LB.build_seed(lb, blocks); M = len(P)
        dem = [lb.arms[v[1]][v[2]] if v[0] == 'a' else (lb.betas[v[1]] - zs[v[1]] if v[0] == 'h' else 0) for v in lab]
        for g0 in range(M + 2):
            cross = sorted(y - x for x, y in P if x < g0 <= y); r0 = M + 1 - len(cross)
            try:
                if W.find_walk(dem, g0, M, 10**6)(g0 - r0, g0 + r0 - 1, tuple(dem), sum(dem)) is not None: found += 1
            except TimeoutError: to += 1
    print(lob, 'n=%d' % lob.n(), 'walks found %d, timeouts %d' % (found, to))
