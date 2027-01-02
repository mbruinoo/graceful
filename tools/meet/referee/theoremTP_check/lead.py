#!/usr/bin/env python3
"""Lead: how often does row A1 (steps, size (Cn)^n) yield to the class row A2 run on the same tree (no size beyond linear-type constants)?
Every A1 position of every rest with n = 4..8 nodes, four size pairs, either pile taken as p. usage: lead.py"""
import collections
import rows
from list import STATS, Fail, Tree
from main import cases, SIZES
res = collections.Counter(); ex = {}
for n in (4, 5, 6, 7, 8):
    for adj, p0, q0, v in cases(n):
        T = Tree(adj, p0, q0, v)
        if len(T.path(p0, q0)) != 3: continue
        z = T.path(p0, q0)[1]
        if min(len(T.path(v, p0)), len(T.path(v, q0))) < len(T.path(v, z)): continue
        br = [c for c in adj[z] if c not in (p0, q0) and (v == z or c != T.path(z, v)[1])]
        if not br: continue
        for a, b in SIZES[:4]:
            # is it row A1 (a node of W off the way)?
            p, q, aa, bb = p0, q0, a, b
            if len(T.path(v, p)) < len(T.path(v, q)): p, q, aa, bb = q, p, b, a
            T2 = Tree(adj, p, q, v); T2.root()
            if not any(T2.W(x, aa, bb) for x in adj if x not in (p, q) and x not in T2.way): continue
            ok = False; why = []
            for P_, Q_, A_, B_ in ((p, q, aa, bb), (q, p, bb, aa)):
                if len(T.path(v, P_)) < len(T.path(v, Q_)): continue
                T3 = Tree(adj, P_, Q_, v); T3.root()
                for odd in (False, True):
                    try: rows.rowA2(T3, A_, B_, len(adj)-1+a+b, z, True, odd); ok = True; break
                    except Exception as e: why.append(str(e)[:40])
                if ok: break
            N = len(adj)-1+a+b
            key = ('v=z' if v == z else 'v beyond z', '%d branch' % min(len(br), 2), 'N even' if N % 2 == 0 else 'N odd', 'class row' if ok else 'not')
            res[key] += 1; ex.setdefault(key, (adj, p, q, v, why))
del STATS['now']
for k in sorted(res): print(k, res[k])
print('total', sum(res.values()), 'by the class row', sum(v for k, v in res.items() if k[3] == 'class row'))
for k in sorted(ex):
    if k[3] == 'not': print(k, ex[k])
