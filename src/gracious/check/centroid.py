"""Centroid-rooted survivors: run the closure, hand the automaton to centroid.cpp, then test
each witness with the direct (any direction) search.  Exits 2 when (B) fails: the large sizes are not settled, or a
witness with k or more edges has no piece.  Sizes with fewer large trees than that are small.py's job.  usage: python3 centroid.py k [maxedges]"""
import sys, os, subprocess, pickle
import check_b as B
from common import load
from direct import Tree, Pieces

k = int(sys.argv[1]); maxe = int(sys.argv[2]) if len(sys.argv) > 2 else 345
here = os.path.dirname(os.path.abspath(__file__))
lines = load(os.environ.get('CERT') or os.path.join(here, '..', 'cert_k%d.jsonl.gz' % k))
c = B.Closer(lines); c.close()
txt = ['%d %d %d' % (len(c.states), len(c.kinds), len(c.trans))]
for i, s in enumerate(c.states):
    txt.append('%d %d' % (c.fin.get(i, -1), c.finish(s, True) != B.BAD))
txt += ['%d %d %d' % t for t in c.trans]
H = int(sys.argv[3]) if len(sys.argv) > 3 else 100
c.sizes()
big = [j for j, v in enumerate(c.kval) if v >= H]
txt.append(' '.join(map(str, [len(big)] + big)))
exe = os.path.join(os.environ.get('OUT', here), 'centroid.bin')
subprocess.run(['g++', '-O2', '-o', exe, os.path.join(here, 'centroid.cpp')], check=True)
out = subprocess.run([exe, str(maxe), str(H)], input='\n'.join(txt), capture_output=True, text=True, check=True).stdout
os.remove(exe)
P = Pieces(lines)
clean, caught, large = [], [], None
for l in out.splitlines():
    f = l.split()
    if f[0] == 'WIT':
        n = int(f[1]); par = list(map(int, f[2:]))
        adj = [[] for _ in range(n)]
        for v in range(1, n):
            adj[v].append(par[v]); adj[par[v]].append(v)
        assert len(par) == n
        (caught if P.find(Tree(adj)) else clean).append((n - 1, par))
    elif f[0] == 'LARGE':
        large = f[2:5]
        print('all sizes: H=%s; survivor possible with >=2 large branches: %s, 1 large: %s, 0 large and >=2H: %s'
              % (f[1], f[2], f[3], f[4]), '-> no survivor with %d or more nodes' % (2*int(f[1])+1) if f[2:5] == ['0','0','0'] else '-> NOT settled')
    else:
        al = [int(x) for x in f[2:]]
print('k=%d: edge numbers <= %d with a centroid-rooted downward-free tree: %d values' % (k, maxe, len(al)))
print(al if len(al) < 60 else (al[:30], '...', al[-10:]))
print('witnesses with NO piece in any direction: edges', [e for e, _ in clean][:40], '(%d)' % len(clean))
print('witnesses that do have a piece pointing toward the centroid:', len(caught))
pickle.dump((clean, caught), open(os.path.join(os.environ.get('OUT', '/tmp'), 'wit%d.pkl' % k), 'wb'))
bad = sorted(e for e, _ in clean if e >= k)
if large != ['0', '0', '0'] or bad:
    print('(B) centroid k=%d FAILS:' % k, 'large sizes not settled' if large != ['0', '0', '0'] else '', 'witnesses without a piece at edges %s' % bad[:10] if bad else '')
    sys.exit(2)
print('(B) centroid k=%d passes; (B) also needs small.py %d M with M >= %d' % (k, k, max(al)))
