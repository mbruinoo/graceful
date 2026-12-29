# check.py: LONG_ARMS_7.md. Second check of both certificates, sharing no code with cover.py or bottom.py.  Variables
# are the boundary positions x0..xK of the line.  For every cell and corner it finds the LARGEST mu such that the cell's
# block order is a rough labelling with every free end (and, in c10, the asked end) at least mu inside its block and every
# piece at least mu long.  The smallest of these over all corners is the margin mu* of the certificate: the conditions
# are linear, so what holds with margin mu* at the corners of a cell holds with it throughout.  Also checks that the
# cells' areas/volumes add up to the whole region.   usage: python3 check.py
import json
import numpy as np
from scipy.optimize import linprog

def margin(order, edges, lengths, assign, pins, asked=None, atleast=None):
    """order: block names from the bottom; edges: ((block, end), (block, end)); lengths: {tuple of blocks: total};
    assign[e]: the boundary above order[assign[e]] takes edge e; pins[block] = (end, at_top) or None;
    asked = (block, t): that block's free tip is at position t.  Returns the largest mu, or None."""
    K = len(order); nx = K + 1; ne = len(edges); nv = nx + ne + 1            # x0..xK, lower points, mu
    def x(i): v = np.zeros(nv); v[i] = 1; return v
    mu = x(nv-1); where = {b: i for i, b in enumerate(order)}
    lo = lambda b: x(where[b]); hi = lambda b: x(where[b]+1)
    E = [(x(0), 0), (x(K), sum(lengths.values()))]; U = []                  # row = value, row <= value
    for blocks, total in lengths.items():
        E.append((sum(hi(b) - lo(b) for b in blocks), total))
    for b in order:
        if b == 'u': E.append((hi(b) - lo(b), 0))
        else: U.append((mu - (hi(b) - lo(b)), 0))
    assert sorted(assign) == sorted(set(assign)) and len(assign) == K - 1 == ne
    for n, (e1, e2) in enumerate(edges):
        k = assign[n]; bd = x(k+1)
        low, high = (e1, e2) if where[e1[0]] < where[e2[0]] else (e2, e1)
        assert where[low[0]] <= k < where[high[0]]
        p = x(nx+n); q = 2*bd - p; free = 0
        for (b, end), pt in ((low, p), (high, q)):
            if b == 'u': E.append((pt - lo(b), 0))
            elif pins[b] is not None and pins[b][0] == end: E.append((pt - (hi(b) if pins[b][1] else lo(b)), 0))
            else:
                free += 1; U.append((lo(b) + mu - pt, 0)); U.append((pt - hi(b) + mu, 0))
        if not free: E.append((p - bd, 0))
    for b, least in (atleast or {}).items(): U.append((lo(b) - hi(b), -least))
    if asked:
        b, t = asked; U.append((lo(b) + mu, t)); U.append((mu - hi(b), -t))
    r = linprog(-mu, A_ub=np.array([u for u, _ in U]), b_ub=[v for _, v in U], A_eq=np.array([e for e, _ in E]),
                b_eq=[v for _, v in E], bounds=[(0, 1)]*nv, method='highs')
    return r.x[-1] if r.status == 0 else None

def interior():
    D = json.load(open('../longarms5/c10.json'))
    name = ['u', 's1', 's2', 'a1', 'a2', 'b1', 'b2']
    edges = [(('u',0),('s1',0)), (('s1',1),('s2',0)), (('u',0),('a1',0)), (('a1',1),('a2',0)),
             (('u',0),('b1',0)), (('b1',1),('b2',0))]
    worst = 1; V = 0; cache = {}
    for cell, i in D['leaves']:
        order, assign, pinend, pintop = D['types'][i]
        for p in cell:
            k = (i, tuple(p))
            if k not in cache:
                a, s, t = p
                pins = {name[j]: (pinend[j], pintop[j]) for j in range(1, 7)}
                assert pins['s2'][0] == 0                       # the asked tip of s2 is not pinned
                m = margin([name[j] for j in order], edges, {('u',):0, ('s1','s2'):s, ('a1','a2'):a, ('b1','b2'):1-a-s},
                           assign, pins, ('s2', t))
                cache[k] = m
            assert cache[k] is not None and cache[k] > 0
            worst = min(worst, cache[k])
        V += abs(np.linalg.det(np.array([np.subtract(cell[j], cell[0]) for j in (1,2,3)])))/6
    whole = 0.5*(1-3*0.1)**2*0.9
    assert abs(V - whole) < 1e-6*whole
    print('inner certificate (c10): %d cells, %d types, smallest margin %.6f' % (len(D['leaves']), len(D['types']), worst))

def ends():
    D = json.load(open('bottom.json')); worst = 1; area = 0
    for cell, i in D['leaves']:
        cuts, order, lv, pin, edges = D['types'][i]
        order = ['s0'] + order; edges = [tuple((b, e) for b, e in ed) for ed in edges]
        for a, s in cell:
            tot = {'s': s, 'a': a, 'b': 1-a-s}; lengths = {('u',): 0}
            for n, cut, two, one in (('s', cuts[0], ('s0','s2'), 's0'), ('a', cuts[1], ('a1','a2'), 'a'), ('b', cuts[2], ('b1','b2'), 'b')):
                lengths[two if cut else (one,)] = tot[n]
            pins = {b: (tuple(pin[b]) if b in pin else None) for b in order}
            pins['s0'] = (1, 1)                                 # linked end of the lowest block: at its top
            m = margin(order, edges, lengths, lv, pins, atleast={'s0': 0.06})
            assert m is not None and m > 0
            # the far part of s must be long enough to take the low places
            worst = min(worst, m)
        area += abs(np.linalg.det(np.array([np.subtract(cell[1], cell[0]), np.subtract(cell[2], cell[0])])))/2
    whole = abs(np.linalg.det(np.array([[0.35, 0.0], [0.0, 0.7]])))/2
    assert abs(area - whole) < 1e-6*whole
    print('end certificate (bottom): %d cells, %d types, smallest margin %.6f' % (len(D['leaves']), len(D['types']), worst))

if __name__ == '__main__':
    ends(); interior()
