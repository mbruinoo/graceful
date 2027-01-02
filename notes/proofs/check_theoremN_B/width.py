# Reader B, Theorem N, section 4: W(t) from its definition (all places and sums, free = not fixed) for both starts, constants in the right
# order but small: L=40, f^2=10^4 Lambda.  The zigzag enters by closed sums; the arms are followed through the squares.
# Tested are the two inequalities behind (W1'): the loss against 10 tau^2/(L Lambda), and the sum of the spans against 10^-7 tau^2/Lambda.
# (W itself can be negative here at large tau: L=40 is far too small for that, the page has L=10^9.)
import random, sys
import numpy as np
L, LAM, f = 40, 10**6, 10**5; f2 = f*f; P0 = 10*f2
assert f2 == 10**4*LAM
def arm(first):
    """places of an arm from X-place 0 through f rounds of squares"""
    out = []; x = 0; r = 0 if first == 0 else 1
    while r < f:
        b0, b1 = r*r-r, r*r+r+1; i = x-b0
        y = r*r+(i+r) % (2*r+1); out.append(y); x = b1+(y-r*r-r) % (2*r+1); out.append(x); r += 1
    return out
ARM = [arm(0), arm(1)]
def climb(s):
    out = []
    while s < P0-f2//L: s += f2//L; out.append(s)
    return out
def tree(rnd, n, kind):
    par = [None]; deg = [0]
    for c in range(1, n):
        p = rnd.randrange(c) if kind == 'random' else c-1-(c-1) % 3 if kind == 'caterpillar' else (c-1)//2 if kind == 'binary' else 0 if kind == 'star' else rnd.choice([0, 1]) if c > 1 and kind == 'two stars' else max(0, c-1-rnd.randrange(3))
        par.append(p)
    return par
def run(rnd, n, kind, start):
    """the low part is number 0 with every stretch of the root hanging at a random low place"""
    par = tree(rnd, n, kind); ch = [[] for _ in par]
    for c in range(1, n): ch[par[c]].append(c)
    coord = {}; i = j = 0; Q = [(0, 0)]; qi = 0
    while qi < len(Q):
        c0, ip = Q[qi]; qi += 1
        for c in ch[c0]:
            if ch[c]: i += 1; coord[c] = 2*LAM*i; Q.append((c, i))
            else: j += 1; coord[c] = LAM*(2*ip+2*j+1)
            coord[c] += rnd.randrange(LAM//8)
    Tp = 32*LAM*n; T = P0+Tp; pl = []; sm = []; z = 0
    if start == 'A':
        d = rnd.choice([0, rnd.randrange(6*f2)]); z = d; p = d//2; fy = p+d % 2; lows = [0, p]
        for a in ARM:
            a = [x+(fy if q % 2 == 0 else p) for q, x in enumerate(a)]; full = [p]+a; c = climb(a[-1]); full += c; lows += [full[rnd.randrange(len(full))]]
            pl += full[1:]; sm += [x+y for x, y in zip(full, full[1:])]; lows += [full[-1]]*2
        t0 = p+f2
    else:
        z = rnd.randrange(6*f2, 7*f2); e = z//2; full = [e, e+2*f2+2+rnd.randrange(f2//10)]; full += climb(full[-1]); pl += full[1:]+[z]; sm += [x+y for x, y in zip(full, full[1:])]+[z]
        lows = [0, z, e, full[-1]]; t0 = z//2+1+f2
    must = [full[-1]]+([pl[-1]] if start == 'B' else [])       # the climbs and u are continued by a stretch of their own
    pl, sm = [np.array(pl, dtype=np.float64)], [np.array(sm, dtype=np.float64)]
    for c in range(1, n):
        q = coord[c]; a = float(P0+coord[par[c]]) if par[c] else float(must.pop()) if must else float(rnd.choice(lows)); b = float(P0+q)
        ln = rnd.choice([1, 2, 5, 10**9, 10**9])
        if ln < 10**9:
            nodes = np.concatenate([[a], P0+q*(1+np.sort(np.random.rand(ln-1))/(2*L)), [b]]); pl.append(nodes[1:]); sm.append(nodes[1:]+nodes[:-1])
        else:
            J = np.arange(0, L*L+1); J = J[(1+(J+.5)/L)*q < Tp]
            s1 = np.concatenate([[a], P0+q*(1+(J+np.random.rand(len(J))/2)/L), [T+1]]); s2 = np.concatenate([[b], P0+q*(1+(J+np.random.rand(len(J))/2)/L), [T+2]])
            pl += [s1[1:-1], s2[:-1]]; sm += [s1[1:]+s1[:-1], s2[1:]+s2[:-1]]
    pl = np.sort(np.concatenate(pl)); sm = np.sort(np.concatenate(sm)); cp, cs = np.cumsum(pl), np.cumsum(sm)
    t = np.unique(np.concatenate([np.linspace(t0, P0, 400), P0+np.geomspace(LAM/10, Tp, 800)]))
    k = np.searchsorted(pl, t); W = t-2*(k*t-np.where(k > 0, cp[k-1], 0)); k = np.searchsorted(sm, 2*t); W += k*2*t-np.where(k > 0, cs[k-1], 0)
    # zigzag: places i//2 for i=0..z, sums 0..z-1
    A = z//2; nx, ny = A+1, (z+1)//2
    tri = lambda n_, t_: n_*t_-n_*(n_-1)/2                     # sum of (t-i) over i<n_, for t>=n_
    W -= 2*(tri(nx, t)+tri(ny, t)); W += tri(z, 2*t)
    tau = t-P0; lo = tau <= 0
    ps = np.array([(coord[c], coord[par[c]] if par[c] else 0) for c in range(1, n)], dtype=np.float64); ps = ps[np.argsort(ps[:, 0])]
    gain = np.concatenate([[0], np.cumsum(ps[:, 0]-ps[:, 1])])[np.searchsorted(ps[:, 0], tau)]      # spans of the children up to tau
    loss = (6*f2-tau+gain-W)[~lo]*L*LAM/tau[~lo]**2             # the page: at most 10
    far = (tau >= 1024*LAM) & (tau <= 32*LAM*n)
    return W[lo].min()/f2, loss.max(), (gain[far]*LAM/tau[far]**2).min() if far.any() else 9, abs(W[0]**.5-f)/f
if __name__ == '__main__':
    rnd = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 1); np.random.seed(1); out = []
    for start in 'AB':
        for kind in ('random', 'caterpillar', 'binary', 'star', 'two stars', 'deep'):
            for n in (4, 30, 300, 1500): out.append((run(rnd, n, kind, start), start, kind, n))
    a = min(r[0][0] for r in out); b = max(r[0][1] for r in out); c = min(r[0][2] for r in out); d = max(r[0][3] for r in out)
    assert a >= .5 and b <= 10 and c >= 1e-7 and d < 1e-3
    print('width.py: %d trees. From the squares to P0: W >= %.3f f^2 (1/2 is used). Above: W >= 6f^2-tau+spans-%.2f*tau^2/(L*Lambda) (10 is used).' % (len(out), a, b))
    print('width.py: spans up to tau >= %.1e tau^2/Lambda (1e-7 is used); |w(b0)/f-1| <= %.0e' % (c, d))
