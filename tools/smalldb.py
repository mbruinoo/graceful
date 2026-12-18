#!/usr/bin/env python3
"""Every graceful labelling of every tree with at most M edges, stored once (small.db, derived, not committed).

    python3 tools/smalldb.py 11        # builds small.db for m <= 11 edges (12 vertices)

Table lab: one row per labelling.
  m      number of edges
  pos    the placement: left end of the bracket of each length 1..m, comma separated
  tree   canonical form of the tree
  root0  the tree as seen from the vertex holding 0 (identifies the pair (tree, vertex))
  deg0   number of neighbours of the 0 vertex
  kind0  leaf / lnb (has a leaf neighbour) / bridge (deep, 2 neighbours) / deep3
  oddleaf  1 if every odd label is a leaf (doubling shape)
  gap    a gap crossed by every bracket if there is one (interlaced), else 0
"""
import sys, os, sqlite3
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
M_ = sys.argv[1] if len(sys.argv) > 1 else '9'
sys.argv = [sys.argv[0], M_]
os.chdir(os.path.join(ROOT, 'src/attack2/explore/zero'))
exec(open('../gog/levels.py').read().split('level={')[0])
def ahu(adj, r, p=-1): return '(' + ''.join(sorted(ahu(adj, c, r) for c in adj[r] if c != p)) + ')'
DB = os.path.join(ROOT, 'small.db')
if os.path.exists(DB): os.remove(DB)
db = sqlite3.connect(DB)
db.execute("create table lab(m int,pos,tree,root0,deg0 int,kind0,oddleaf int,gap int)")
for m in range(1, M + 1):
    rows = []
    for pos in all_graceful(m):
        adj = [[] for _ in range(m + 1)]
        for i, p in enumerate(pos): adj[p].append(p + i + 1); adj[p + i + 1].append(p)
        d = len(adj[0]); ln = any(len(adj[y]) == 1 for y in adj[0])
        kind = 'leaf' if d == 1 else 'lnb' if ln else 'bridge' if d == 2 else 'deep3'
        gap = next((g for g in range(1, m + 1) if all(p < g <= p + i + 1 for i, p in enumerate(pos))), 0)
        rows.append((m, ','.join(map(str, pos)), min(ahu(adj, x) for x in range(m + 1)), ahu(adj, 0), d, kind,
                     int(all(len(adj[x]) == 1 for x in range(1, m + 1, 2))), gap))
    db.executemany("insert into lab values(?,?,?,?,?,?,?,?)", rows); db.commit()
    print('m=%d: %d labellings' % (m, len(rows)), flush=True)
db.execute("create index l1 on lab(m,root0)"); db.execute("create index l2 on lab(m,tree)"); db.commit()
