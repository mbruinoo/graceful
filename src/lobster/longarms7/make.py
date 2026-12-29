# make.py: LONG_ARMS_7.md. From the two certificates, the rough labelling for lengths a, s (b = 1-a-s) and the far end
# of s at the fraction f of its colour, written for build.cpp.  usage: python3 make.py a s f file
import sys, json
import numpy as np
from scipy.optimize import linprog
a, s, f = map(float, sys.argv[1:4]); out = open(sys.argv[4], 'w')

def inside(cell, p):
    M = np.array([np.subtract(v, cell[0]) for v in cell[1:]]).T
    w = np.linalg.solve(M, np.subtract(p, cell[0])); return min(w) > -1e-9 and sum(w) < 1 + 1e-9

def solve(order, edges, lengths, assign, pins, asked=None, atleast={}):
    """as check.py: largest margin; returns the block lengths"""
    K = len(order); ne = len(edges); nx = K+1; nv = nx+ne+1
    def x(i): v = np.zeros(nv); v[i] = 1; return v
    mu = x(nv-1); where = {b: i for i, b in enumerate(order)}
    lo = lambda b: x(where[b]); hi = lambda b: x(where[b]+1)
    E = [(x(0), 0)]; U = []
    for blocks, total in lengths.items(): E.append((sum(hi(b)-lo(b) for b in blocks), total))
    for b in order:
        if b != 'u': U.append((mu-(hi(b)-lo(b)), 0))
    for n, (e1, e2) in enumerate(edges):
        bd = x(assign[n]+1)
        low, high = (e1, e2) if where[e1[0]] < where[e2[0]] else (e2, e1)
        p = x(nx+n); q = 2*bd-p; free = 0
        for (b, end), pt in ((low, p), (high, q)):
            if b == 'u': E.append((pt-lo(b), 0))
            elif pins[b] is not None and pins[b][0] == end: E.append((pt-(hi(b) if pins[b][1] else lo(b)), 0))
            else: free += 1; U.append((lo(b)+mu-pt, 0)); U.append((pt-hi(b)+mu, 0))
        if not free: E.append((p-bd, 0))
    if asked: b, t = asked; U.append((lo(b)+mu, t)); U.append((mu-hi(b), -t))
    for b, l in atleast.items(): U.append((lo(b)-hi(b), -l))
    r = linprog(-mu, A_ub=np.array([u for u, _ in U]), b_ub=[v for _, v in U], A_eq=np.array([e for e, _ in E]),
                b_eq=[v for _, v in E], bounds=[(0, 1)]*nv, method='highs')
    assert r.status == 0 and r.x[-1] > 0
    return {b: float(r.x[where[b]+1]-r.x[where[b]]) for b in order}, float(r.x[-1])

flip = f > 0.945            # the top places come from the bottom ones by turning the labelling inside out
g = 1-f if flip else f
if g < 0.055:
    D = json.load(open('bottom.json'))
    if a > 1-a-s: a, swap = 1-a-s, 1          # the certificate names a <= b
    for cell, i in D['leaves']:
        if inside(cell, (a, s)): break
    cuts, order, assign, pin, edges = D['types'][i]
    order = ['s0'] + order; edges = [tuple(map(tuple, e)) for e in edges]
    tot = {'s': s, 'a': a, 'b': 1-a-s}; lengths = {('u',): 0}; stretch = {}
    for nm, cut, two, one in (('s', cuts[0], ('s0','s2'), 's0'), ('a', cuts[1], ('a1','a2'), 'a'), ('b', cuts[2], ('b1','b2'), 'b')):
        lengths[two if cut else (one,)] = tot[nm]
        for bl in (two if cut else (one,)): stretch[bl] = nm
    pins = {b: (tuple(pin[b]) if b in pin else None) for b in order}; pins['s0'] = (1, 1)
    ln, m = solve(order, edges, lengths, assign, pins, atleast={'s0': 0.06})
    asked = ('s0', 0)
else:
    D = json.load(open('../longarms5/c10.json'))
    name = ['u','s1','s2','a1','a2','b1','b2']
    edges = [(('u',0),('s1',0)), (('s1',1),('s2',0)), (('u',0),('a1',0)), (('a1',1),('a2',0)), (('u',0),('b1',0)), (('b1',1),('b2',0))]
    for cell, i in D['leaves']:
        if inside(cell, (a, s, g)): break
    order, assign, pinend, pintop = D['types'][i]
    order = [name[j] for j in order]
    pins = {name[j]: (pinend[j], pintop[j]) for j in range(1, 7)}
    lengths = {('u',):0, ('s1','s2'):s, ('a1','a2'):a, ('b1','b2'):1-a-s}
    stretch = {b: b[0] for b in name[1:]}
    ln, m = solve(order, edges, lengths, assign, pins, ('s2', g))
    asked = ('s2', 1)
# blocks from the bottom: B id junction length pinned-end at-top stretch piece; E block end block end boundary; A block end
ids = {b: i for i, b in enumerate(order)}
for b in order:
    j = int(b == 'u'); k, top = (0, 0) if j else (pins[b] if pins[b] else (1, 0))
    print('B', ids[b], j, '%.9f' % ln[b], k, top, '-' if j else stretch[b], file=out)
for n, (x, y) in enumerate(edges): print('E', ids[x[0]], x[1], ids[y[0]], y[1], assign[n], file=out)
print('A', ids[asked[0]], asked[1], '%.9f' % g, int(flip), file=out)
print('margin', m, file=sys.stderr)
