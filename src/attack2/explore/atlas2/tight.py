# tight.py DATA [mmax] [cls] : hardest vertex / pair to feed: least FRACTION of placements of the class in which the
# vertex orbit receives a leaf (L or D; L only) or the pair orbit is a D pair; and LD-only label-0 losses in detail.
import sys; sys.path.insert(0, '.'); import atlasq
A = atlasq.Atlas(sys.argv[1]); mmax = int(sys.argv[2]) if len(sys.argv) > 2 else A.max_m()
cls = sys.argv[3] if len(sys.argv) > 3 else 'LD'
fmt = lambda T: ' '.join('%d-%d' % e for e in T.edges)
for m in range(2, mmax + 1):
    best = {}
    for T in A.trees(m):
        if cls not in T.counts_by: continue
        c = T.counts_by[cls]; N = T.counts[cls]
        for v in range(T.n):
            for k in ('vr', 'vl'):
                x = (c[k][v] / N, c[k][v], N, fmt(T), v)
                if k not in best or x < best[k]: best[k] = x
        for p, k in c['pc'].items():
            x = (k / N, k, N, fmt(T), p)
            if 'pc' not in best or x < best['pc']: best['pc'] = x
    print('n=%2d' % (m + 1), '  '.join('%s: %.4f (%d of %d) [%s] at %s' % (k, *best[k]) for k in ('vr', 'vl', 'pc')))
if A.suffix:
    print('label-0 losses of LD against all graceful (vertex can be 0 in a graceful placement, never in an LD one):')
    for m in range(1, mmax + 1):
        for T in A.trees(m):
            d = T.sets['G']['zero'] - T.sets['LD']['zero']
            if d: print('  n=%d [%s] vertices %s ; G-placements with it at 0: %s' % (T.n, fmt(T), sorted(d), [T.counts_by['G']['vz'][v] for v in sorted(d)]))
