"""Coverage of size vectors from bases with seams, using rotation atoms.
A base = stems (mid, hub, leaves) of a centre-0 growth placement; seams computed by seams().
At a seam (p, c) with all hubs <= p, the hubs whose mid is above p are 'alive'; for alive hubs
with shifts +a (=h-c>0) and -b (<0), the rotation atom gives b leaves to the first, a to the
second (block of size a+b); a hub with shift 0 gets single leaves."""
import itertools
from seamsat import seams
from math import gcd
def atoms(st):
    gens = set(); J = len(st)
    for p, c in seams(st):
        alive = [i for i, (x, h, L) in enumerate(st) if x > p]
        for i in alive:
            s = st[i][1] - c
            if s == 0:
                v = [0] * J; v[i] = 1; gens.add(tuple(v))
            for j in alive:
                t = st[j][1] - c
                if s > 0 > t:
                    v = [0] * J; v[i] += -t; v[j] += s; gens.add(tuple(v))
    return sorted(gens)
def reachable(gens, J, N):
    R = {tuple([0] * J)}; frontier = list(R)
    while frontier:
        nf = []
        for v in frontier:
            for g in gens:
                w = tuple(a + b for a, b in zip(v, g))
                if max(w) <= N and w not in R: R.add(w); nf.append(w)
        frontier = nf
    return R
def coverage(bases, J, N):
    data = []
    for st in bases:
        beta = tuple(len(L) for _, _, L in st)
        data.append((beta, reachable(atoms(st), J, N)))
    unc = []
    for vec in itertools.combinations_with_replacement(range(N, 0, -1), J):
        ok = False
        for beta, R in data:
            for perm in set(itertools.permutations(vec)):
                inc = tuple(a - b for a, b in zip(perm, beta))
                if min(inc) >= 0 and inc in R: ok = True; break
            if ok: break
        if not ok: unc.append(vec)
    return unc
if __name__ == "__main__":
    b1 = [(10, 1, [2, 5]), (11, 3, [8, 9]), (7, 4, [6])]
    b2 = [(10, 1, [5]), (11, 3, [2, 8, 9]), (7, 4, [6])]
    for b in (b1, b2): print(atoms(b), seams(b))
    u = coverage([b1, b2], 3, 30); print(len(u), u[:40])
