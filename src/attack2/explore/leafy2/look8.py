# The smallest leafy tree that is not a caterpillar: centre c with one leaf and three pendant 2-paths (n = 8).
# List its buildable placements with c at label 0 and one build sequence for each.
from lib import *
import itertools
level = {norm([(0, 1)])}
for n in range(3, 9): level = {insert(E, g, t) for E in level for g, t, r in catalogue(E)}
def is_target(E):
    nb = adj(E); deg = sorted(len(x) for x in nb)
    if deg != [1,1,1,1,2,2,2,4]: return False
    c = [v for v in range(8) if len(nb[v]) == 4][0]
    return sorted(len(nb[w]) for w in nb[c]) == [1, 2, 2, 2]
T = [E for E in level if is_target(E)]
print('buildable placements of the tree:', len(T))
for E in sorted(T):
    nb = adj(E); c = [v for v in range(8) if len(nb[v]) == 4][0]
    if c != 0: continue
    print('placement', list(E), 'centre at 0; removable leaves', removable(E))
    for F in build_sequence(E): print('   ', list(F))
    print(draw(E))
