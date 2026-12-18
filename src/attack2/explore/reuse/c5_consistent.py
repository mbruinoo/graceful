# C5. "Consistent labelling" (Younso p.60, App. J) = "positive consistent labelling / positive seed" (Liu p.4):
#   root at 0, other labels distinct positive integers, set of positive labels = set of edge lengths (gaps allowed).
#   Younso p.60: "Every unused rank through N may then be filled by a leaf at zero."  (Liu, proof of Cor 1.5, p.5.)
# (a) Check the iff:  T + k leaves at u is graceful with 0 at u   <=>   T has a consistent labelling at u of span <= m+k
#     (m = |T|-1), by two independent searches, all rooted trees n <= NA, k <= KA.
# (b) Least span: delta(T,u) = (least span) - m = least number of leaves at u that makes u carry 0.
#     Younso Thm 11: span <= 2^312 * |T|;  Liu Thm 1.4: span <= 10^106 * m.  Here: the exact least value, n <= NB.
# usage: python3 c5_consistent.py ZTAB.pkl NA KA NB
import sys, pickle, itertools
from common import ahu, from_ahu, adjacency, rooted_forms

D = pickle.load(open(sys.argv[1], 'rb')); Z = D['Z']
NA, KA, NB = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
RF = rooted_forms(max(NA, NB))

def add_leaves(key, k):
    E, n = from_ahu(key)
    E = E + [(0, n + i) for i in range(k)]
    return ahu(adjacency(E, n + k), 0)

def consistent_exists(key, span):
    """brute force: injective labels in [0, span], root 0, positive labels == lengths (as sets)."""
    E, n = from_ahu(key)
    if n == 1: return True
    for labs in itertools.permutations(range(1, span + 1), n - 1):
        f = (0,) + labs
        L = {abs(f[a] - f[b]) for a, b in E}
        if L == set(labs):
            return True
    return False

# (a)
agree = dis = 0
for n in range(1, NA + 1):
    for key in sorted(RF[n]):
        for k in range(0, KA + 1):
            g = add_leaves(key, k) in Z[n - 1 + k]
            c = consistent_exists(key, n - 1 + k)
            if g == c: agree += 1
            else:
                dis += 1; print('DISAGREE', key, k, g, c)
print(f'(a) n<={NA}, k<={KA}: {agree} agree, {dis} disagree')

# (b)
from collections import Counter
for n in range(1, NB + 1):
    dist = Counter(); bad = []
    for key in RF[n]:
        d = 0
        while add_leaves(key, d) not in Z[n - 1 + d]:
            d += 1
        dist[d] += 1
        if d >= 1: bad.append(key)
    print(f'(b) n={n}: rooted trees={len(RF[n])}, least span - m: {dict(sorted(dist.items()))}')
