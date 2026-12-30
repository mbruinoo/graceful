"""Section 5: uneven patterns. (a) delta = 1, mu <= 1/2; (b) delta = 2, every pattern q/(2k^2) times; (c) delta = 2 with some patterns missing
(section 11). Each time: sum Var >= q|eta|^2/(2k) and sum (1-|G|^2) >= q Delta/2."""
import sys, numpy as np
from groups import G
rng = np.random.default_rng(2); ok = True
def both(g, d, cnt, a, b):
    """(sum Var)/(q|eta|^2/2k), (sum 1-|G|^2)/(q Delta/2); first with (a,b) as real vectors in W, then as angles"""
    k = g.k; q = cnt.sum(); A, B = a-a.mean(), b-b.mean(); T = B[g.add]
    F = A[:, None]+T if d == 1 else A[:, None, None]+T[:, :, None]+T[:, None, :]
    H = a[:, None]+b[g.add] if d == 1 else a[:, None, None]+b[g.add][:, :, None]+b[g.add][:, None, :]
    D = 1-abs(np.exp(2j*np.pi*H).mean(0))**2
    return (cnt*F.var(0)).sum()/(q*(A@A+B@B)/(2*k)), (cnt*D).sum()/(q*D.mean()/2) if D.mean() > 1e-9 else 9
def climb(g, d, cnt, steps=150):
    out = []
    for which in (0, 1):
        c = g.ch[rng.integers(g.k)]; e = rng.choice([.05, .3, 1]); a, b = -d*c+e*rng.normal(size=g.k), c+e*rng.normal(size=g.k); v = both(g, d, cnt, a, b)[which]
        for i in range(steps):
            A, B = a+.2*rng.normal(size=g.k)*(rng.random(g.k) < .3), b+.2*rng.normal(size=g.k)*(rng.random(g.k) < .3); w = both(g, d, cnt, A, B)[which]
            if w < v: a, b, v = A, B, w
        out.append(v)
    return out
def mu(g, cnt): return max(abs((cnt*np.exp(2j*np.pi*c)).sum()) for c in g.ch[1:])/cnt.sum()
low = [9, 9]; miss = 0; N = 0
for t in range(150):
    g = G(*[(2,), (3,), (5,), (7,), (2, 2), (2, 4)][t % 6]); cnt = rng.random(g.k)**rng.integers(1, 9)
    if rng.random() < .5: cnt[rng.integers(g.k)] = 0
    m = mu(g, cnt)
    if m > .5: cnt = cnt+cnt.sum()*(2*m-1)/g.k      # adding a flat part divides mu by 2m
    assert mu(g, cnt) <= .5+1e-9; miss += (cnt == 0).any(); N += 1
    low = [min(x, y) for x, y in zip(low, climb(g, 1, cnt))]
print('(a) %d count vectors with mu <= 1/2, %d of them with a pattern missing: least ratios %.3f, %.3f (need 1)' % (N, miss, *low)); ok &= min(low) >= 1-1e-9 and miss > 5
low = [9, 9]
for t in range(60):
    g = G(*[(2,), (3,), (4,), (5,), (2, 2)][t % 5]); k = g.k; cnt = np.full((k, k), .5/k**2); cnt[rng.integers(k), rng.integers(k)] += .5   # half flat, half on one pattern
    low = [min(x, y) for x, y in zip(low, climb(g, 2, cnt))]
print('(b) half the free nodes on one pattern: least ratios %.3f, %.3f (need 1)' % tuple(low)); ok &= min(low) >= 1-1e-9
# (c) the four-point step: sum over a set B with at most b cells per line is <= 9 (b/k) of the whole
top = 0
for t in range(60):
    g = G(*[(4,), (6,), (9,), (12,), (3, 3)][t % 5]); k = g.k; B = np.zeros((k, k)); B[np.arange(k), rng.permutation(k)] = 1
    for i in range(40):
        a, b = rng.choice([.05, .3, 1])*rng.normal(size=(2, k)); b[rng.random(k) < rng.random()] = 0
        if i % 4 == 0: b = .5*(rng.random(k) < .5)
        F = a[:, None, None]+b[g.add][:, :, None]+b[g.add][:, None, :]; D = 1-abs(np.exp(2j*np.pi*F).mean(0))**2
        if D.mean() > 1e-9: top = max(top, (B*D).sum()*k/D.sum())
        # the pointwise inequality D(z,w) <= 3(row + column + all)
        ok &= (D <= 3*(D.mean(1)[:, None]+D.mean(0)[None]+D.mean())+1e-9).all()
print('(c) share of one cell per line, times k: at most %.2f (allowed 9); pointwise inequality holds: %s' % (top, ok)); ok &= top <= 9
g = G(4); cnt = np.eye(4); v = both(g, 2, cnt, 0*g.ch[0], np.array([0, .5, 0, 0]))[1]
print('control, delta = 2 with the patterns (z, z) only: ratio %.3f' % v); ok &= v < 1
cnt = np.array([1., 0, 0, 0, 0]); b = rng.normal(size=5); w = both(G(5), 1, cnt, -b, b); print('control, delta = 1 with one pattern only: ratios %.3f, %.3f' % w); ok &= min(w) < 1
sys.exit(not ok)
