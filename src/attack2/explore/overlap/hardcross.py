# hardcross.py : are the trees with no buildable placement (leafy/missing<n>.txt) inside the families known to be graceful?
# Prints, per n, the family signature of each hard tree, and the count of trees that are neither buildable nor in a family.
import sys, networkx as nx
from collections import Counter
from overlap import caterpillar, symmetrical, legs, firecracker, banana
sys.path.insert(0, '../coverage'); from cover import covered
def sig(T):
    L = legs(T)
    bits = [caterpillar(T), nx.diameter(T) <= 5, symmetrical(T), L is not None and len(L) <= 4,
            L is not None and L == list(range(1, len(L) + 1)), firecracker(T), banana(T), covered(T)]
    return ''.join(c if b else '.' for c, b in zip('ABCDEFGH', bits))
def lobster(T):
    H = T.subgraph([v for v in T if T.degree(v) > 1]); H2 = H.subgraph([v for v in H if H.degree(v) > 1]); return all(H2.degree(v) <= 2 for v in H2)
for n in range(12, int(sys.argv[1]) + 1):
    c = Counter(); lob = 0; none = []
    for l in open(f'../leafy/missing{n}.txt'):
        t = [int(x) for x in l.replace('-', ' ').split()]; T = nx.Graph(list(zip(t[::2], t[1::2]))); s = sig(T); c[s] += 1
        if s == '........': none.append(l.strip()); lob += lobster(T)
    tot = sum(c.values())
    print(f"n={n}: hard trees {tot}; in some classical family {tot - c['........']}; in none {c['........']} (of which lobsters {lob})")
    print('   ' + '  '.join(f'{s}:{k}' for s, k in sorted(c.items(), key=lambda x: -x[1])))
    for l in none[:3]: print('   e.g. in none:', l)
