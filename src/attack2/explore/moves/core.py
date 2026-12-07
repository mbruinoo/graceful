# Cores and defects (leaf moves only).
# removable leaf v (bracket length r): brackets strictly over v == brackets longer than r   (Lemma LR)
# defect(v) = number of brackets that violate this (longer but not over v, or shorter but over v)
# core(E)   = what is left after removing removable leaves until none is left (claim: independent of the order)
import sys, itertools, random
from collections import Counter
def tree(E, n):
    par = list(range(n))
    def f(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    for a, b in E:
        ra, rb = f(a), f(b)
        if ra == rb: return False
        par[ra] = rb
    return True
def leaves(E, n):
    deg = [0] * n
    for a, b in E: deg[a] += 1; deg[b] += 1
    return [v for v in range(n) if deg[v] == 1]
def defect(E, v):
    r = [b - a for a, b in E if v in (a, b)][0]
    return sum(1 for a, b in E if v not in (a, b) and ((b - a > r) != (a < v < b)))
def remove(E, v): return tuple(sorted((a - (a > v), b - (b > v)) for a, b in E if v not in (a, b)))
def core(E, order):
    E = tuple(sorted(E))
    while len(E) > 1:
        n = len(E) + 1; R = [v for v in leaves(E, n) if defect(E, v) == 0]
        if not R: break
        E = remove(E, order(R))
    return E
def main():
    random.seed(1)
    for n in range(5, int(sys.argv[1]) + 1):
        m = n - 1; tot = 0; diff = 0; coresz = Counter(); mind = Counter(); dia = 0
        for pos in itertools.product(*[range(n - d) for d in range(1, m + 1)]):
            E = [(pos[d - 1], pos[d - 1] + d) for d in range(1, m + 1)]
            if not tree(E, n): continue
            tot += 1; c1 = core(E, min); c2 = core(E, max); c3 = core(E, random.choice)
            diff += not (c1 == c2 == c3); coresz[len(c1) + 1] += 1
            L = leaves(E, n); D = [defect(E, v) for v in L]; mind[min(D)] += 1
            R = [v for v, d in zip(L, D) if d == 0]          # diamond: removable leaves stay removable
            for u in R:
                for v in R:
                    if u != v and len(E) > 2:
                        F = remove(E, v); u2 = u - (u > v)
                        if u2 not in leaves(F, n - 1) or defect(F, u2) != 0: dia += 1
        print(f"n={n}: placements {tot}; order-dependent cores {diff}; diamond failures {dia}; core size (vertices) -> count {dict(sorted(coresz.items()))}; least defect over leaves -> count {dict(sorted(mind.items()))}", flush=True)

if __name__ == "__main__": main()
