# describe.py DATA [mmax] : counts by tag, tightness of the universal statements, single-placement coverage,
# and LD-versus-graceful differences (when DATA is an ALL=1 run).
import sys
sys.path.insert(0, '.')
import numpy as np
import atlasq

A = atlasq.Atlas(sys.argv[1])
mmax = int(sys.argv[2]) if len(sys.argv) > 2 else A.max_m()
ALL = A.suffix == '_all'
fmt = lambda T: ' '.join('%d-%d' % e for e in T.edges)

print('== counts by tag (placements = labelled edge sets on 0..m; L = reachable by L alone, D = by D alone)')
print(' m      graceful           LD     L-reach     D-reach      both(L&D)   mixed(only LD)  trees  trees-with-L  trees-with-D')
for m in range(1, mmax + 1):
    R = A.records(m); f = R['flags']; T = A.trees(m)
    ld = f & 4 > 0
    print('%2d %12s %12d %11d %11d %11d %11d %8d %8d %8d' % (
        m, len(R) if ALL else '-', ld.sum(), (f & 1 > 0).sum(), (f & 2 > 0).sum(), ((f & 3) == 3).sum(),
        (ld & (f & 3 == 0)).sum(), len(T), sum(t.counts['L'] > 0 for t in T), sum(t.counts['D'] > 0 for t in T)))

print('\n== fewest LD-buildable placements per tree, and tightness (class LD)')
for m in range(1, mmax + 1):
    T = A.trees(m)
    t0 = min(T, key=lambda t: t.counts['LD'])
    line = ' n=%2d fewest placements %d (%s)' % (m + 1, t0.counts['LD'], fmt(t0))
    if all('LD' in t.counts_by for t in T):
        best = None
        for t in T:
            for v in range(t.n):
                k = t.counts_by['LD']['vr'][v]
                if best is None or k < best[0]: best = (k, t, v)
        line += ' | min #placements where v receives (L or D): %d, tree %s, v=%d' % (best[0], fmt(best[1]), best[2])
        bp = None
        for t in T:
            for p, k in t.counts_by['LD']['pc'].items():
                if bp is None or k < bp[0]: bp = (k, t, p)
        line += ' | min for a D pair: %d, tree %s, pair %s' % (bp[0], fmt(bp[1]), bp[2])
    print(line)

print('\n== single-placement coverage (class LD): trees with NO placement in which ... ')
print(' n  #trees | every vertex L-or-D receiver | every vertex L receiver | every leaf removable | every leaf removable to LD')
for m in range(1, mmax + 1):
    T = A.trees(m)
    if not all('LD' in t.counts_by for t in T): continue
    c = [sum(t.counts_by['LD'][k] == 0 for t in T) for k in ('allRecv', 'allLrecv', 'allRem', 'allRemB')]
    ex = [next((fmt(t) for t in T if t.counts_by['LD'][k] == 0), '') for k in ('allRecv', 'allRem', 'allRemB')]
    print('%2d %6d | %6d | %6d | %6d | %6d    first: allRecv[%s] allRem[%s] allRemB[%s]' % (m + 1, len(T), *c, *ex))

if ALL:
    print('\n== LD versus all graceful: per tree, vertices/pairs available in some graceful placement but in no LD one')
    for m in range(1, mmax + 1):
        T = A.trees(m); diff = {}
        for t in T:
            if 'LD' not in t.sets: diff.setdefault('no LD placement', []).append(t); continue
            for name in ('zero', 'Lrecv', 'Drecv', 'rem', 'Dpair', 'remPair'):
                if t.sets['G'][name] - t.sets['LD'][name]: diff.setdefault(name, []).append(t)
        print(' n=%2d' % (m + 1), {k: len(v) for k, v in diff.items()},
              {k: fmt(v[0]) for k, v in diff.items()} if diff else '')

print('\n== label 0: vertices that never sit at 0 (class LD), by degree and number of leaf neighbours')
for m in range(1, mmax + 1):
    T = A.trees(m); prof = {}
    for t in T:
        if 'LD' not in t.sets: continue
        deg = [0] * t.n; nb = [[] for _ in range(t.n)]
        for a, b in t.edges: deg[a] += 1; deg[b] += 1; nb[a].append(b); nb[b].append(a)
        for v in set(range(t.n)) - t.sets['LD']['zero']:
            key = (deg[v], sum(deg[w] == 1 for w in nb[v]))
            prof[key] = prof.get(key, 0) + 1
    print(' n=%2d (deg, leaf-nbrs): count' % (m + 1), dict(sorted(prof.items())))
