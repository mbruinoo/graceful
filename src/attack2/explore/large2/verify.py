# Independent replay of wfind witnesses.  For every "status=found" line: start from the start placement,
# apply each move (gap g, receiver old label t, new T-vertex w), checking Lemma IC from scratch (the new
# edge set must have all lengths 1..m+1 distinct) and that the new edge is an edge of T; at the end the
# mapped edges must be exactly T's edges.  Runs are recounted from the definition in wfind.cpp.
# Usage: python3 verify.py file.out [file2.out ...]   -> prints "verified k, bad b" per file
import sys

def check(line):
    f = dict(tok.split('=', 1) for tok in line.split()[1:] if '=' in tok and not tok.startswith('tree'))
    tree = line.split(' tree=')[1].split()
    TE = set()
    for t in tree:
        a, b = map(int, t.split('-')); TE.add(frozenset((a, b)))
    st = f['start'].split(':', 1)[1]
    P = [tuple(map(int, e.split('-'))) for e in st.split(',')]          # labelled edges
    mp = list(map(int, f['map'].split(',')))                            # label -> T vertex
    m = len(P)
    assert sorted(b - a for a, b in P) == list(range(1, m + 1))
    for a, b in P: assert frozenset((mp[a], mp[b])) in TE
    cg, cr, runs = -1, 0, 0
    moves = [tuple(map(int, x.split('.'))) for x in f['moves'].split(',')] if f.get('moves') else []
    for g, t, w in moves:
        assert 0 <= g <= m + 1 and 0 <= t <= m
        assert w not in mp and frozenset((mp[t], w)) in TE
        sh = lambda x: x + 1 if x >= g else x
        Q = [(sh(a), sh(b)) for a, b in P] + [tuple(sorted((g, sh(t))))]
        assert sorted(b - a for a, b in Q) == list(range(1, m + 2)), 'not graceful'
        r = abs(g - sh(t))
        mp = [mp[x] for x in range(g)] + [w] + [mp[x] for x in range(g, m + 1)]
        if g == 0 or g == m + 1:
            if cg >= 0 and g == 0: cg += 1
        else:
            if not (cg == g and cr == r): runs += 1
            cg, cr = (g if t < g else g + 1), r
        P = Q; m += 1
    assert set(frozenset((mp[a], mp[b])) for a, b in P) == TE, 'wrong tree'
    assert runs == int(f['runs']), ('runs', runs, f['runs'])
    return True

for fn in sys.argv[1:]:
    ok = bad = 0
    for line in open(fn):
        if 'status=found' not in line: continue
        try:
            check(line); ok += 1
        except AssertionError as e:
            bad += 1; print('BAD', line.split()[0], e)
    print(f'{fn}: verified {ok}, bad {bad}')
