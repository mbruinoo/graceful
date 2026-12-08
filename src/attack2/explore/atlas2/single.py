# single.py DATA [mmax] : single-placement statements.
#  (s1) every placement of the class has every vertex an L-or-D receiver (per-placement universal): count of
#       placements failing and the smallest one;
#  (s2) every tree has one placement of the class in which every vertex is an L-or-D receiver;
#  (s3) every tree has one placement in which every pair {u,v} (u = v allowed) is a D pair (Python, m <= 9).
import sys; sys.path.insert(0, '.'); import atlasq, numpy as np
A = atlasq.Atlas(sys.argv[1]); mmax = int(sys.argv[2]) if len(sys.argv) > 2 else A.max_m()
fmt = lambda T: ' '.join('%d-%d' % e for e in T.edges)
for cls in ('LD', 'D', 'L'):
    print('== class', cls)
    for m in range(1, mmax + 1):
        R = A.records(m); f = R['flags']; full = (1 << (m + 1)) - 1
        sel = {'LD': f & 4 > 0, 'D': f & 2 > 0, 'L': f & 1 > 0}[cls]
        bad = sel & (((R['Lr'] | R['Dr']) & full) != full)
        ex = ''
        if bad.any():
            P = atlasq.Placement(A, m, R[np.nonzero(bad)[0][0]], A.trees(m)[int(R[np.nonzero(bad)[0][0]]['tree'])])
            ex = '%s non-receivers(labels) %s' % (P, sorted(set(range(m + 1)) - set(P.receivers) - set(P.Dreceivers)))
        T = A.trees(m)
        s2 = [t for t in T if cls in t.counts_by and t.counts[cls] > 0 and t.counts_by[cls]['allRecv'] == 0]
        line = ' n=%2d s1: %d of %d placements have a non-receiver %s | s2 fails for %d trees %s' % (
            m + 1, bad.sum(), sel.sum(), ex, len(s2), fmt(s2[0]) if s2 else '')
        if m <= 9 and cls == 'LD':
            s3bad = 0; first = None
            for t in T:
                ok = False
                for P in A.placements(m, tree=t.id, cls='LD'):
                    pairs = set((min(u, v), max(u, v)) for g1, g2, u, v in P.Dmoves)
                    if len(pairs) == (m + 1) * (m + 2) // 2: ok = True; break
                if not ok:
                    s3bad += 1; first = first or t
            line += ' | s3 fails for %d trees %s' % (s3bad, fmt(first) if first else '')
        print(line)
