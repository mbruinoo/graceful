"""Check the writeup's explicit port gaps (sections 2-4) against the ports found by definition."""
import sys
from core import *
from fams import *
Lmax = int(sys.argv[1]); n = {}
for L in range(1, Lmax + 1):
    if L >= 10 and L % 12 in (1, 10):
        line, r = F_line(L); E = tree_TabL(0, 0, L); adj = adj_of(E)
        Ed = (r + 1) // 2; F = L - r; c = (r + 3) // 2; z = Ed + c
        Fe = (L + 3) // 4 if L % 2 else (L + 6) // 4; assert (Fe + 2) % 3 == 0; q = (Fe + 2) // 3
        assert line.index(P(r + 1)) == z and is_port(line, adj, Ed, 'A') and is_port(line, adj, z + q, 'B'), L
        assert len(shadow(line, adj, Ed)) == r + 2 and len(shadow(line, adj, z + q)) == len(line) - 2 * q
        assert Ed < z + q < line.index('A') < line.index('B'); n['F'] = n.get('F', 0) + 1
    if L >= 16 and L % 12 == 4:
        line, r = G_line(L); E = tree_TabL(1, 0, L); adj = adj_of(E)
        Ed = (r + 1) // 2; z = line.index(P(r + 1)); q = (L + 20) // 12; assert (L + 20) % 12 == 0
        assert is_port(line, adj, Ed, 'B') and is_port(line, adj, z + q, 'A'), L
        assert Ed < z + q < line.index('B') < line.index('A'); n['G'] = n.get('G', 0) + 1
    for nm, cond, k in (('Z', L >= 16 and L % 15 == 1, L), ('W', L % 30 == 25, (L - 3) // 2)):
        if not cond: continue
        line = (Z_chain if nm == 'Z' else W_chain)(L)[0]; E = tree_TabL(1, 0, L); adj = adj_of(E)
        gB = line.index('x1'); gA = line.index('w') + 1
        assert is_port(line, adj, gA, 'A') and is_port(line, adj, gB, 'B'), (nm, L)
        if nm == 'Z': assert gA == len(line)
        eB = 2 * (k - 1) // 5; ex = 2 * eB
        t = 0 if nm == 'Z' else L - k
        assert len(shadow(line, adj, gB)) == ex + 3 + t, (nm, L)
        n[nm] = n.get(nm, 0) + 1
print('explicit port gaps confirmed:', n)
