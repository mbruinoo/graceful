# dstats.py FILE... : for every D step in found builds, classify the two new points' gaps
# (end = gap 0 or m+1, interior otherwise) and their receivers (end label 0/m or interior),
# and whether the receiver was a leaf of the current tree (so the move lengthens a bare leg).
import sys, collections
C = collections.Counter(); W = collections.Counter()
for fn in sys.argv[1:]:
    for line in open(fn):
        if 'status=found' not in line: continue
        F = dict(t.split('=', 1) for t in line.split()[1:] if '=' in t)
        E = [tuple(map(int, e.split('-'))) for e in F['start'].split(':', 1)[1].split(',')]
        m = len(E)
        for step in F['steps'].split(','):
            k, gs, es = step.split(':'); gaps = list(map(int, gs.split('/')))
            parts = [p for p in es.split(';') if not p.startswith('-')]
            newE = [tuple(map(int, p.split('-'))) for p in parts]
            deg = collections.Counter(x for e in E for x in e)
            if k == 'D':
                X, Y = gaps[0], gaps[1] + 1
                def old(p): return p - (p > X) - (p > Y)
                tags = []
                for (t, x), g in zip(newE, gaps):
                    o = old(t)
                    ge = 'gE' if g in (0, m + 1) else 'gI'
                    te = 'tE' if o in (0, m) else 'tI'
                    lf = 'leaf' if deg[o] == 1 else 'inner'
                    tags.append(f'{ge}/{te}/{lf}')
                C[' + '.join(sorted(tags))] += 1
                W['same_t' if old(newE[0][0]) == old(newE[1][0]) else 'two_t'] += 1
            sh = lambda z: z + sum(1 for g in gaps if z >= g)
            E = [(sh(a), sh(b)) for a, b in E] + newE
            if k in 'PD': m += 2
            else: m += 1
for k, v in C.most_common(): print(v, k)
print(dict(W))
