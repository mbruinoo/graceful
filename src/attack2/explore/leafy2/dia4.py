# Diameter-4 leafy trees: centre c with b leaves and arms s_1..s_k carrying a_1..a_k leaves.
# List buildable placements with c at label 0 for given (b; a_1..a_k).
import sys
from lib import *
def shape(E):
    nb = adj(E); n = len(nb); c = 0
    leaves = sum(1 for w in nb[c] if len(nb[w]) == 1)
    arms = sorted(len(nb[w]) - 1 for w in nb[c] if len(nb[w]) > 1)
    for w in nb[c]:
        for x in nb[w]:
            if x != c and len(nb[x]) != 1: return None
    return (leaves, tuple(arms))
want = (int(sys.argv[1]), tuple(sorted(int(a) for a in sys.argv[2:])))
n = 1 + want[0] + len(want[1]) + sum(want[1])
level = {norm([(0, 1)])}
for k in range(3, n + 1):
    # anchored: once a vertex sits at 0 keep it (gaps >= 1)
    level = {insert(E, g, t) for E in level for g, t, r in catalogue(E) if g >= 1}
hits = [E for E in level if shape(E) == want]
print(want, 'n =', n, 'anchored buildable placements with centre at 0:', len(hits))
for E in sorted(hits)[:int(10)]:
    nb = adj(E)
    print('  c-nbrs', sorted(nb[0]), ' edges', [e for e in E])
