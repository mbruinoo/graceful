# universal.py DATA [mmax] [cls...] : test the universal statements of brief item 2 on the atlas, per n = m + 1.
# For each statement: number of trees where it fails, and the smallest failing tree with the failing vertices/pairs
# (canonical vertex numbers; edges given on canonical vertices).
import sys
sys.path.insert(0, '.')
import atlasq

A = atlasq.Atlas(sys.argv[1])
mmax = int(sys.argv[2]) if len(sys.argv) > 2 else A.max_m()
classes = sys.argv[3:] or ['LD', 'L', 'D', 'G']


def allpairs(n, diag):
    return {(u, v) for u in range(n) for v in range(u if diag else u + 1, n)}


STATS = [
    ('a  every vertex at label 0', lambda T, S: set(range(T.n)) - S['zero']),
    ('b1 every vertex an L receiver', lambda T, S: set(range(T.n)) - S['Lrecv']),
    ('b2 every vertex in a D pair', lambda T, S: set(range(T.n)) - S['Drecv']),
    ('b3 every vertex L recv or in D pair', lambda T, S: set(range(T.n)) - S['Lrecv'] - S['Drecv']),
    ('b4 every pair u<v a D pair', lambda T, S: allpairs(T.n, False) - S['Dpair']),
    ('b5 every vertex: D pair (v,v)', lambda T, S: {(v, v) for v in range(T.n)} - S['Dpair']),
    ('b6 every pair incl. u=v', lambda T, S: allpairs(T.n, True) - S['Dpair']),
    ('c1 every leaf removable (graceful)', lambda T, S: set(T.leaves()) - S['rem']),
    ('c2 every leaf removable to LD-buildable', lambda T, S: set(T.leaves()) - S['remB']),
    ('c3 every leaf pair removable (graceful)', lambda T, S: {(a, b) for a in T.leaves() for b in T.leaves() if a < b} - S['remPair']),
    ('c4 every leaf pair removable to LD-buildable', lambda T, S: {(a, b) for a in T.leaves() for b in T.leaves() if a < b} - S['remPairB']),
]

for cls in classes:
    print('=== class', cls, '(placements: LD = LD-buildable, L = L-only reachable, D = D-only reachable, G = all graceful)')
    first = {}
    rows = []
    for m in range(1, mmax + 1):
        Ts = A.trees(m)
        row = [m + 1, len(Ts), sum(1 for T in Ts if cls in T.sets)]
        for name, f in STATS:
            bad = 0
            for T in Ts:
                if cls not in T.sets:
                    continue
                if name.startswith('c') and T.n < (3 if name.startswith(('c1', 'c2')) else 4):
                    continue
                if name.startswith('b5') or name.startswith('b6') or name.startswith('b4'):
                    if T.n < 2: continue
                miss = f(T, T.sets[cls])
                if miss:
                    bad += 1
                    if name not in first:
                        first[name] = (T, sorted(miss))
            row.append(bad)
        rows.append(row)
    print('n  #trees #trees-with-placement | failures per statement:', ' | '.join(s[0][:2] for s in STATS))
    for r in rows:
        print('%2d %6d %6d |' % tuple(r[:3]), ' '.join('%5d' % x for x in r[3:]))
    for name, _ in STATS:
        if name in first:
            T, miss = first[name]
            deg = [0] * T.n
            for a, b in T.edges: deg[a] += 1; deg[b] += 1
            print('  first failure  %-44s n=%d tree %s ; missing %s ; degrees %s' % (name, T.n, ' '.join('%d-%d' % e for e in T.edges), miss, deg))
        else:
            print('  never fails    %-44s (n <= %d)' % (name, mmax + 1))
