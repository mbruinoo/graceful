# Worked examples: the fed order of the strand rule and the lobster rule, and the final rail.
# Rail: one character per label 0..m; capital = inner vertex (letter by order of feeding), '.' = leaf.
from walk import build
from strand import make as smake, slots
from lobster2 import make as lmake, variants
import string
def show(adj, X, r, prio, title):
    tr = []
    res, (P, lab) = build(adj, X, len(adj[X]), r, prio, trace=tr)
    name = {X: 'X'}
    for i, (_, v, _) in enumerate(tr): name[v] = string.ascii_uppercase[i % 26]
    print(f'{title}: r = {r}, result {res}, {len(adj)} vertices')
    print('  fed: ' + ' '.join(f'{name[v]}{s}{c}' for s, v, c in tr) + '   (letter, side a/b, children)')
    print('  rail: ' + ''.join(name.get(v, '.') if len(adj[v]) > 1 else '.' for v in lab))
L, _ = slots([[2, 2], [2, 2], [2, 2]])
adj, order = smake(4, L)
show(adj, 0, 4, lambda info, v: (order[v][0], v), 'Strand rule: spider, centre X with 4 leaves, 3 legs of 2 vertices, 2 leaves each')
tl, pl = [2, 5, 4, 4, 5, 2], [[], [], [1], [2], [], []]
adj, T = lmake(tl, pl)
for pr in variants(T):
    try: show(adj, T[1], 3, pr, 'Lobster rule: spine of 4, one pendant per spine vertex (path ends count)'); break
    except TypeError: continue
