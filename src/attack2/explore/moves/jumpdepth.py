# How many bracket jumps does a stuck placement need before a leaf becomes removable?  (leaf moves only; BFS)
import sys, itertools
from collections import Counter
from core import tree, leaves, defect
def free(E, n): return any(defect(E, v) == 0 for v in leaves(E, n))
def nbrs(E, n):
    m = n - 1
    for d in range(1, m + 1):
        for a in range(n - d):
            if a != E[d - 1][0]:
                F = E[:d - 1] + ((a, a + d),) + E[d:]
                if tree(F, n): yield F
for n in range(5, int(sys.argv[1]) + 1):
    m = n - 1; depth = Counter()
    for pos in itertools.product(*[range(n - d) for d in range(1, m + 1)]):
        E = tuple((pos[d - 1], pos[d - 1] + d) for d in range(1, m + 1))
        if not tree(E, n) or free(E, n): continue
        seen = {E}; fr = [E]; k = 0; done = False
        while not done:
            k += 1; nf = []
            for X in fr:
                for F in nbrs(X, n):
                    if F in seen: continue
                    if free(F, n): done = True; break
                    seen.add(F); nf.append(F)
                if done: break
            fr = nf
        depth[k] += 1
    print(f"n={n}: stuck {sum(depth.values())}; jumps needed -> count {dict(sorted(depth.items()))}", flush=True)
