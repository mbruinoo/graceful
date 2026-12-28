#!/usr/bin/env python3
"""Reader B: labellings for the refused words up to 27 nodes whose trees do have one.
witness.py find missed27.txt > seven.txt   searches (minutes);  witness.py check missed27.txt seven.txt   tests from the definition."""
import sys
from small import parity, adj, canon, search
words = [l.split() for l in open(sys.argv[2])]
none = {canon(adj(w)[2]) for l in open('exceptions_B.txt') for w in l.split()[1:]}
rest = {}
for w, n in words:
    c = canon(adj(w)[2])
    if not parity(w) and c not in none: rest.setdefault(c, []).append(w)
if sys.argv[1] == 'find':
    for ws in rest.values(): print(ws[0], *search(ws[0]))
else:
    got = {}
    for l in open(sys.argv[3]):
        w, *f = l.split(); f = list(map(int, f))
        colour, edges, a = adj(w)
        assert len(f) == len(colour)
        assert all(sorted(f[v] for v in range(len(f)) if colour[v] == k) == list(range(colour.count(k))) for k in (0, 1))
        assert sorted(f[x]+f[y] for x, y in edges) == list(range(len(edges)))
        got[canon(a)] = 1
    assert set(rest) == set(got)
    print(len(got), 'trees labelled, all tested from the definition; with', len(none), 'trees without, they cover every refused word that is not a parity word')
