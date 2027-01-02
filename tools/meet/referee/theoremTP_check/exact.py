#!/usr/bin/env python3
"""usage: exact.py path_to_compiled_exact n amax : every rest with n nodes, every p,q,v, 3 <= a,b <= amax"""
import sys, subprocess, networkx as nx
from main import cases
def isD(adj, p, q, v):
    return len(adj) == 3 and v not in (p, q) and len(adj[v]) == 2
exe, n, amax = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
inp = []; meta = []
for adj, p, q, v in cases(n):
    for a in range(3, amax+1):
        for b in range(3, amax+1):
            E = [(x, y) for x in adj for y in adj[x] if x < y]
            inp.append('%d %s %d %d %d %d %d' % (n, ' '.join('%d %d' % e for e in E), p, q, a, b, v)); meta.append((adj, p, q, v, a, b))
out = subprocess.run([exe], input='\n'.join(inp)+'\n', capture_output=True, text=True)
res = out.stdout.split()
bad = [m for m, r in zip(meta, res) if r == '0']
D = [m for m in bad if isD(*m[:4])]
print('n', n, 'amax', amax, 'asked', len(meta), 'answered', len(res), 'no labelling', len(bad), 'of which D(a,b) middle', len(D), out.stderr[:100])
for m in [m for m in bad if not isD(*m[:4])][:10]: print('  NOT D:', m)
