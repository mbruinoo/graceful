# defect2.py N : as defect.py, but collect ALL single-swap repairs of each blocked (placement, vertex) pair, over all
# gaps, and ask which symmetry-invariant KINDS of repair are available for how many pairs.  Kinds (all invariant under
# the mirror x -> M-x and under renaming vertices):
#   L  the new leaf is one of the two swapped vertices        W  the blocked vertex w is one of them
#   LW the swap is exactly (new leaf, w)                       N  the two swapped vertices are neighbours in the tree
#   A  the two labels are adjacent numbers                     E  the leaf was forced in at an end gap (0 or M)
#   LN the new leaf is swapped with a neighbour of w           LL the new leaf is swapped with another leaf
import sys, itertools
from collections import Counter
from defect import placements, missing, force, swap
N = int(sys.argv[1])
for n in range(5, N + 1):
    m = n - 1; M = m + 1; rep = 0; avail = Counter(); nrep = []
    for E in placements(n):
        for w in range(n):
            Fs = [force(E, g, w) for g in range(0, m + 2)]
            if any(missing(F, M) == 0 for F in Fs): continue
            kinds = set(); cnt = 0
            for g, F in enumerate(Fs):
                ww = w + (w >= g); adj = {}
                for a, b in F: adj.setdefault(a, set()).add(b); adj.setdefault(b, set()).add(a)
                for i, j in itertools.combinations(range(M + 1), 2):
                    if missing(swap(F, i, j), M): continue
                    cnt += 1; o = j if i == g else i
                    if g in (i, j): kinds.add('L')
                    if ww in (i, j): kinds.add('W')
                    if {i, j} == {g, ww}: kinds.add('LW')
                    if j in adj[i]: kinds.add('N')
                    if j - i == 1: kinds.add('A')
                    if g in (0, M): kinds.add('E')
                    if g in (i, j) and o in adj[ww] and o != g: kinds.add('LN')
                    if g in (i, j) and len(adj[o]) == 1: kinds.add('LL')
            if cnt:
                rep += 1; nrep.append(cnt)
                for k in kinds: avail[k] += 1
    nrep.sort()
    print(f"n={n}: one-swap-repairable blocked pairs {rep}; repairs per pair: min {nrep[0]}, median {nrep[len(nrep)//2]}, max {nrep[-1]}; "
          f"pairs having a repair of kind: " + ' '.join(f"{k}:{avail[k]}" for k in ['L','W','LW','N','A','E','LN','LL'])); sys.stdout.flush()
