# B3: exhaustive search of all symmetric subsets of [-m,m], m<=8 (also ALL subsets of size 2,4 not nec. symmetric... see below)
from ref import *
import itertools
for m in range(1, 9):
    blocks = ss_blocks(m, cap=1)
    bysize = defaultdict(list)
    for B in blocks: bysize[len(B)].append(B)
    odd_wo0 = [B for B in blocks if len(B)%2==1 and 0 not in B]
    even_w0 = [B for B in blocks if len(B)%2==0 and 0 in B]
    print("m=%d sizes of self-similar symmetric subsets: %s ; size2: %d size4: %d ; odd w/o 0: %d ; even with 0: %d" % (
        m, {s: len(v) for s, v in sorted(bysize.items())}, len(bysize[2]), len(bysize[4]), len(odd_wo0), len(even_w0)))
# stronger: do not assume symmetry in the subset, only check ALL subsets of size 2 and 4 of [-m,m] (symmetric ones are the only ones allowed to be blocks)
for m in range(1, 9):
    W = list(range(-m, m+1)); c = {2:0, 4:0}
    for s in (2, 4):
        for B in itertools.combinations(W, s):
            if psis_for_set(list(B), 1) and set(B) == {-x for x in B}: c[s] += 1
    print("m=%d symmetric 2/4-subsets that are self-similar:" % m, c)
# consequence: achievable copy counts for one spider type (sum of block sizes, one 0-block + even>=6 blocks), m<=8
for m in range(3, 9):
    blocks = ss_blocks(m, cap=1); P = partitions_into(m, blocks)
    cnt = set()
    for p in P:
        for r in range(1, len(p)+1):
            for sub in itertools.combinations(p, r): cnt.add(sum(len(B) for B in sub))
    print("m=%d: copy counts a single type can get: %s ; missing in 1..%d: %s" % (m, sorted(cnt), 2*m+1, [x for x in range(1, 2*m+2) if x not in cnt]))
