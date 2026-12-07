# Worked example for Theorem G: seed K (9 vertices, not a caterpillar), twins at W, then a caterpillar grown at label 0.
import sys; sys.argv = [sys.argv[0], '2', '3']
from check import catalogue, insert, removable, edges, to_a
from corona2 import buildable
import networkx as nx
from scan2 import is_cat
a = to_a([(4, 5), (1, 3), (2, 5), (2, 6), (2, 7), (1, 7), (0, 7), (0, 8)])
def show(tag, a):
    E = edges(a); G = nx.Graph(E); R = removable(a)
    print(f'{tag}: edges by length {E}; removable leaves {sorted(R)}; W {sorted({p for p, d in R.values()})}; '
          f'buildable {buildable(a)}; caterpillar {is_cat(G)}; degrees {sorted((d for _, d in G.degree()), reverse=True)}')
show('seed', a)
# twin of leaf 6 (parent 2, length 4): gap 6, new leaf on 2
a = to_a(insert(a, 6, 2)); show('twin at 2 (gap 6)', a)
# twin of leaf 3 (parent 1, length 2): gap 3
a = to_a(insert(a, 3, 1)); show('twin at 1 (gap 3)', a)
m = len(a); a = to_a(insert(a, m + 1, 0)); show('top insertion (leaf on label 0)', a)
m = len(a); a = to_a(insert(a, 0, m)); show('bottom insertion (leaf on the top)', a)
m = len(a); a = to_a(insert(a, m + 1, 0)); show('top insertion (leaf on label 0)', a)
