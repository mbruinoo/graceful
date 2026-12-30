"""Section 8 for k = 2, where the cell C is flat: the real integral over C, cut into M1, M2, M3 and the outside, at the theorems' own size
(uneven patterns, wanted counts at the largest allowed distance D, tilt solved for). eta = (a, -a; b, -b), |eta|^2 = 2(a^2 + b^2).
python3 regions.py fig   also draws figures/bound_fourier_B.png"""
import sys, math
import numpy as np
PI = np.pi; ok = True
def setup(d, cnt):
    """rows: pattern -> its two values of v in the coordinates (a, b): eta.v(y)"""
    P = [(z,) for z in (0, 1)] if d == 1 else [(z, w) for z in (0, 1) for w in (0, 1)]; s = (1, -1)
    return np.array([[[s[y], sum(s[(y-z) % 2] for z in p)] for y in (0, 1)] for p in P], float), np.array(cnt, float)
def tilt(V, cnt, t):
    lam = np.zeros(2)
    for i in range(60):
        p = np.exp(V@lam); p /= p.sum(1, keepdims=True); mean = (p[:, :, None]*V).sum(1); C = np.einsum('p,py,pyi,pyj->ij', cnt, p, V-mean[:, None], V-mean[:, None])
        lam = lam-np.linalg.solve(C, cnt@mean-t)
    return lam, p, mean, C
def fields(V, cnt, p, mean, C, a, b):
    X = 2*PI*np.einsum('pyi,i...->py...', V-mean[:, None], np.array([a, b])); m = lambda j: np.einsum('p,py,py...->...', cnt, p, X**j)
    lf = np.einsum('p,p...->...', cnt, np.log(np.einsum('py,py...->p...', p, np.exp(1j*X))+1e-300)); return lf, m(2), m(4), X
star = {1: [(i/4, j/4) for i in range(-3, 4) for j in range(-3, 4) if (i+j) % 2 == 0], 2: [(i/2, j/4) for i in range(-2, 3) for j in range(-3, 4)]}
def cell(d, a, b): return np.all([(a-x)**2+(b-y)**2 >= a*a+b*b-1e-12 for x, y in star[d]], 0)
rho0 = 1/(2*PI*10**.5); r = 2; T0 = 3.3*r+30; volC = {1: 2*(1/8), 2: 2*(1/8)}
def pieces(d, cnt, t, N=401):
    V, cnt = setup(d, cnt); q = cnt.sum(); lam, p, mean, C = tilt(V, cnt, t); g0 = 2/(2*PI)/np.sqrt(np.linalg.det(C))   # integral of g, d eta = 2 da db
    e, U = np.linalg.eigh(C); w = np.linspace(-13, 13, N); x, y = np.meshgrid(w, w); a, b = np.einsum('ij,j...->i...', U/np.sqrt(e)/(2*PI), np.array([x, y])); da = (w[1]-w[0])**2/np.sqrt(np.linalg.det(C))/(2*PI)**2*2
    lf, m2, m4, X = fields(V, cnt, p, mean, C, a, b); inM = (2*(a*a+b*b) <= rho0**2); big = m2 > T0; val = np.exp(lf)*da/g0
    out = {'M1': inM & ~big & (m4 <= 1), 'M2': inM & ~big & (m4 > 1), 'M3': inM & big}; R = {k: (val[i].real.sum(), abs(val[i]).sum()) for k, i in out.items()}
    w = np.linspace(-.5, .5, 301); a, b = np.meshgrid(w, w); i = cell(d, a, b); lf, *_ = fields(V, cnt, p, mean, C, a, b); far = i & (2*(a*a+b*b) > rho0**2)
    R['outside'] = (0, np.exp(lf.real[far]).sum()*2*(w[1]-w[0])**2/g0); dec = (lf.real+q*2*(a*a+b*b)/88)[i].max(); return R, lam, dec
def exact(d, cnt, t):
    """probability of the lattice point t under the even law, by convolution"""
    V, cnt = setup(d, cnt); law = {(0., 0.): 1.}
    for v, c in zip(V, cnt.astype(int)):
        for _ in range(c):
            n = {}
            for s, pr in law.items():
                for y in (0, 1): k = (s[0]+v[y][0], s[1]+v[y][1]); n[k] = n.get(k, 0)+pr/2
            law = n
    return law.get(tuple(t), 0)
# 1. the inversion formula with one cell: against the exact law
for d, cnt, t, no in ((1, (30, 20), (2., 2.), (2., 0.)), (2, (15, 9, 11, 13), (2., 0.), (3., 0.))):
    V, c = setup(d, cnt); w = (np.arange(800)+.5)/800-.5; a, b = np.meshgrid(w, w); i = cell(d, a, b); f = np.ones_like(a, complex)
    for v, n in zip(V, c): f = f*((np.exp(2j*PI*(v[0][0]*a+v[0][1]*b))+np.exp(2j*PI*(v[1][0]*a+v[1][1]*b)))/2)**n
    P = (f*np.exp(-2j*PI*(a*t[0]+b*t[1])))[i].real.sum()*2/800**2/volC[d]; E = exact(d, cnt, t); off = exact(d, cnt, no)
    print('delta=%d, %d free nodes: integral over one cell %.6f, exact probability %.6f; off the lattice %g' % (d, c.sum(), P, E, off)); ok &= E > 0 and abs(P/E-1) < .02 and off == 0
# 2. the four pieces at the theorems' size
for name, m, D in (('Theorem 1', 1e7*4*math.log(32), lambda n: math.sqrt(2*n)*(1+math.sqrt(math.log(32)))+2), ('Theorem 3', 4e7, lambda n: math.sqrt(1.1*(2*n+8))+2)):
    q = m/18; low = 9; hi = {'M2': 0, 'M3': 0, 'outside': 0}; lm = 0; dec = -9e99
    for d, sh in ((1, (.5, .5)), (1, (.75, .25)), (2, (.25,)*4), (2, (.625, .125, .125, .125)), (2, (.125, .625, .125, .125))):
        for ang in np.arange(0, 2*PI, PI/4):
            V, c = setup(d, [q*x for x in sh]); t = c@V.mean(1)+D(m)*math.sqrt(2)*np.array([math.cos(ang), math.sin(ang)])   # |(x,-x;y,-y)/2| = |(x,y)|/sqrt 2
            R, lam, de = pieces(d, c, t); low = min(low, R['M1'][0]); lm = max(lm, np.linalg.norm(lam)/math.sqrt(2)); dec = max(dec, de)
            for k in hi: hi[k] = max(hi[k], R[k][1])
    print('%s, k = 2, m = %.2g, 40 cases: M1 >= %.5f; |f| on M2, M3, outside <= %.1e, %.1e, %.1e of the Gaussian; tilt |lambda| <= %.4f; |f| <= exp(-q|eta|^2/88) on C: %s'
          % (name, m, low, hi['M2'], hi['M3'], hi['outside'], lm, dec <= 1e-6)); ok &= low > .99 and hi['M2'] < 1e-4 and hi['M3'] < .0068 and hi['outside'] < 1e-9 and dec <= 1e-6
R, *_ = pieces(1, (15, 5), np.array([5., 0.])); print('control, 20 free nodes: M1 gives only %.3f, the rest of the cell up to %.3f' % (R['M1'][0], R['M2'][1]+R['M3'][1]+R['outside'][1])); ok &= R['M1'][0] < R['M2'][1]+R['M3'][1]+R['outside'][1]
if 'fig' in sys.argv:
    import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt; from matplotlib.colors import ListedColormap
    q = 1500; V, c = setup(1, (q*.6, q*.4)); lam, p, mean, C = tilt(V, c, c@V.mean(1)); fig, ax = plt.subplots(1, 2, figsize=(13.4, 6.2), dpi=130)
    w = np.linspace(-.3, .3, 700); a, b = np.meshgrid(w, w); lf, *_ = fields(V, c*30/q, p, mean, C, a, b)
    im = ax[0].imshow(np.exp(lf.real), extent=(-.3, .3)*2, origin='lower', cmap='Blues', vmin=0, vmax=1); s = .25
    ax[0].plot([s, 0, -s, 0, s], [0, s, 0, -s, 0], color='#D9480F', lw=2.4); pts = [x for x in star[1] if max(map(abs, x)) <= .3]; ax[0].plot(*zip(*pts), 'k.', ms=9)
    ax[0].set_title('1. The oscillation |f|, 30 free nodes, k = 2.\nDark: large. Dots: dual lattice. Orange: the cell, one peak only.', fontsize=11.5); fig.colorbar(im, ax=ax[0], shrink=.75)
    z = .05; w = np.linspace(-z, z, 900); a, b = np.meshgrid(w, w); lf, m2, m4, X = fields(V, c, p, mean, C, a, b); inM = 2*(a*a+b*b) <= rho0**2; big = m2 > T0
    reg = np.where(~inM, 3, np.where(big, 2, np.where(m4 > 1, 1, 0))); assert set(np.unique(reg)) == {0, 1, 2, 3}
    ax[1].imshow(reg, extent=(-z, z)*2, origin='lower', cmap=ListedColormap(['#5B9BD5', '#F0A93B', '#E3E3E3', '#ffffff'])); cs = ax[1].contour(a, b, np.exp(lf.real), levels=[.01, .1, .5], colors='k', linewidths=1); ax[1].clabel(cs, fmt='|f| = %g', fontsize=9)
    for x, y, tx in ((0, -.004, 'M1'), (.0125, .0125, 'M2'), (-.031, -.002, 'M3'), (.04, .043, 'outside')): ax[1].text(x, y, tx, fontsize=14, ha='center', weight='bold')
    ax[1].set_title(f'2. Near the middle, {q} free nodes: the four regions.\nThe Gaussian lives in M1. The other three together give under 1%\nat the size of the theorem.', fontsize=11.5)
    for x in ax: x.set_xlabel('node part of η'); x.set_ylabel('edge part of η')
    fig.tight_layout(); fig.savefig('../../../figures/bound_fourier_B.png')
sys.exit(not ok)
