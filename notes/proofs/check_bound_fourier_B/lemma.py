"""Section 7: |eta|^2 <= 4 k Delta on the cell. Tested as dist(theta, H)^2 <= 4 Delta (mean over coordinates), by hill climbing;
and <= Delta/4 whenever Delta <= 1/8. Control: H without its slopes."""
import sys, numpy as np
from groups import G
rng = np.random.default_rng(1)
def circ(x):
    """min over c of mean ||x_i - c||^2, exactly"""
    x = np.sort(x % 1); k = len(x); return min(np.var(np.concatenate([x[j:], x[:j]+1])) for j in range(k))
def Delta(g, d, a, b):
    ea, eb = np.exp(2j*np.pi*a), np.exp(2j*np.pi*b); k = g.k
    B = eb[g.add]                                   # B[y][z] = e(b(y+z))
    M = (ea[:, None]*B).mean(0) if d == 1 else np.einsum('y,yz,yw->zw', ea, B, B)/k
    return 1-np.mean(abs(M)**2)
def dist(g, d, a, b, slopes=True):
    return min(circ(a+d*c)+circ(b-c) for c in (g.ch if slopes else g.ch[:1]))
def climb(g, d, start, steps, small=False, slopes=True):
    a, b = start; best = 0
    f = lambda a, b: (lambda D: (dist(g, d, a, b, slopes)/D if D > 1e-9 and not (small and D > .125) else 0))(Delta(g, d, a, b))
    best = f(a, b); s = .3
    for i in range(steps):
        A, B = a.copy(), b.copy(); j = rng.integers(2*g.k); (A if j < g.k else B)[j % g.k] += s*rng.normal(); v = f(A, B)
        if v > best: a, b, best = A, B, v
        else: s = max(.01, s*.997)
    return best
ok = True; worst = ws = 0
for mod in ((2,), (3,), (4,), (5,), (6,), (8,), (12,), (2, 2), (2, 4), (3, 3), (2, 2, 2)):
    g = G(*mod)
    for d in (1, 2):
        for t in range(6):
            c = g.ch[rng.integers(g.k)]; e = [.02, .1, .3, 1, .05, .5][t]
            st = (-d*c+e*rng.normal(size=g.k), c+e*rng.normal(size=g.k))
            worst = max(worst, climb(g, d, st, 500)); ws = max(ws, climb(g, d, st, 300, small=True))
for k in (16, 32):                                  # functions chosen to fool it
    g = G(k); e = np.arange(k)/k
    for d in (1, 2):
        for b in (e/2, 1.5*e, e*e*k/2, .5*(e < .5), .5*(e == 0), .1*np.sin(2*np.pi*e), .25*np.sin(4*np.pi*e)):
            for a in (0*e, -d*b, -d*b[::-1]):
                D = Delta(g, d, a, b)
                if D > 1e-9: v = dist(g, d, a, b)/D; worst = max(worst, v); ws = max(ws, v if D <= .125 else 0)
print('largest dist^2/Delta: %.3f (allowed 4); with Delta <= 1/8: %.3f (allowed 0.25)' % (worst, ws)); ok &= worst <= 4 and ws <= .25
g = G(5); c = g.ch[1]; v = dist(g, 1, -c+1e-3*rng.normal(size=5), c, False)/Delta(g, 1, -c+1e-3*rng.normal(size=5), c)
print('control, H without slopes: %.0f' % v); ok &= v > 4
sys.exit(not ok)
