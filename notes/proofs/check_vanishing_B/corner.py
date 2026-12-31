"""The corner of notes/proofs/vanishing_B.md, section 5, built and checked exactly.
Two rules for the far nodes are compared:
  'pairs'  the rule of the page: jumps are taken two by two, one far node low, one high, same block of C0*g numbers
  'altern' the rule of VANISHING version 2 (ends alternate, any allowed number), with an unlucky choice:
           low far nodes in the nearest third of what is allowed, high far nodes in the farthest third.
Written from the text of vanishing_B.md; no code shared with src/blurred/corner.py."""
import sys, random
import numpy as np
C0, C2 = 2, 80          # small stand-ins for the constants of the page

def make_paths(m, g, K, shape, rng):
    """each path: the sorted positions (0..g-1) of its K slots, out of g+1 nodes"""
    out = []
    for k in range(m):
        if shape == 'random': s = rng.sample(range(g), K)
        elif shape == 'crowded': s = rng.sample(range(0, min(g, 2*K)), K)       # near one end of the path
        elif shape == 'parity': s = [2*i for i in rng.sample(range(g//2), K)] if rng.random() < .5 \
                                 else [2*i+1 for i in rng.sample(range(g//2), K)]
        s = sorted(s)
        out.append(s)
    f = out[0]
    if sum(p < g/2 for p in f) < K/2: f = sorted(g-1-p for p in f)
    rest = sorted(out[1:], key=lambda s: sum(p % 2 == 0 for p in s))
    return [f]+rest

def row(z, g, T):
    if z < C2*g: return 1, z-max(g//4, z//8), z
    if z <= .04*T: return 2, 7*z/8, z
    if z <= .06*T: return 3, .6*z, .04*T
    if z < .5*T: return 4, max(7*z/8, .05*T+1), z
    if z < .9*T: return 5, z/2+.03*T, min(.54*T, z)
    return 6, .82*T+1, min(.95*T-1, z)

def corner(g, K, m, shape, rule, seed, rot0=1, rot=2):
    rng = random.Random(seed); T = m*g/2
    paths = make_paths(m, g, K, shape, rng)
    N = int(2.6*T)
    taken = np.zeros((2, N), bool); greedy = np.zeros((2, N), bool); stock = np.zeros((2, N), bool)
    far = [[], []]; fr = [0, 0]; nb = N//(C0*g)+2; farb = np.zeros(nb, int)
    k0 = -(-int(1.1*T)//g); k1 = -(-int(1.62*T)//g)
    zone = lambda k: 0 if .041*T <= k*g/2 <= .049*T else 1 if .561*T <= k*g/2 <= .609*T else None
    r = [random.Random(rot0), random.Random(rot)]
    places = np.zeros(2*N, np.int8); openp = []; pend = {}; zoneslots = [[], []]; zonenum = [[[], []], [[], []]]
    alt = [0]; maxD = 0; nextend = 0; last = None; lastpl = -1; nn = 0

    def fill(z):
        R, lo, hi = row(z, g, T); lo = int(np.ceil(lo)); hi = int(hi)
        lo = max(lo, max(fr)+1)
        y = np.arange(lo, hi+1); x = z-y; ok0 = (x >= 0) & ~((x > .04*T) & (x <= .05*T))
        us = []
        for e in (0, 1):                                  # e: end of the far node
            u = ok0.copy(); u[ok0] = greedy[1-e][x[ok0]] & ~taken[e][y[ok0]]; us.append(u)
        if R == 1:
            c = [(int(yy), e) for e in ((0, 1) if len(far[0]) <= len(far[1]) else (1, 0)) for yy in y[us[e]][:1]]
            if not c: raise RuntimeError('row 1 empty')
            yy, e = c[0]
        elif rule == 'altern':
            e = alt[0]; alt[0] ^= 1
            c = y[us[e] & (farb[y//(C0*g)] < 60)]
            if len(c) == 0: raise RuntimeError('no slot, row %d' % R)
            i = rng.randrange(max(1, len(c)//3)); yy = int(c[i] if e == 0 else c[-1-i])
        else:
            b = y//(C0*g)
            if R in pend:
                B = pend.pop(R); e = 1; c = y[us[1] & (b == B)]
                if len(c) == 0: raise RuntimeError('pair broken, row %d' % R)
            else:
                n0 = np.bincount(b[us[0]], minlength=nb); n1 = np.bincount(b[us[1]], minlength=nb)
                lo2 = max(row(min(z+2*g, .04*T if R == 2 else .06*T if R == 3 else .5*T-1 if R == 4 else .9*T-1 if R == 5 else z+2*g), g, T)[1], max(fr)+g)
                b0 = np.arange(nb)
                good = np.flatnonzero((n0 >= 3) & (n1 >= 3) & (b0*C0*g >= lo2) & ((b0+1)*C0*g <= hi+1)
                                      & ((z+2*g-b0*C0*g <= .04*T) | (z-(b0+1)*C0*g > .05*T)))
                if len(good) == 0: raise RuntimeError('no block, row %d' % R)
                B = int(good[np.argmax(np.minimum(n0, n1)[good]-farb[good])]); pend[R] = B; e = 0; c = y[us[0] & (b == B)]
            yy = int(c[0] if e == 0 else c[-1])           # unlucky choice inside the block too
        greedy[1-e][z-yy] = False; taken[e][yy] = True; far[e].append(yy); farb[yy//(C0*g)] += 1
        assert places[z] == 0, 'place twice'; places[z] = 1

    for k, s in enumerate(paths):
        zk = zone(k); st = set(s)
        if zk is None: order = list(range(g)); 
        else:
            d = r[zk].randrange(g+1); order = list(range(d+1, g+1))+list(range(d))
        odd = [p for p in s if p % 2 == 0]; ev = [p for p in s if p % 2]
        gset = set(odd[:(len(odd)+1)//2]) | set(ev[:len(ev)//2])       # smallest positions first
        for i, p in enumerate(order):
            e = nextend; nextend ^= 1; v = fr[e]
            while taken[e][v]: v += 1
            newpiece = i == 0 or p != order[i-1]+1
            if last is not None:
                pl = last+v; js = list(range(lastpl+1, pl))+([pl] if newpiece else [])
            else: pl = -1; js = []
            # taken numbers in between are passed now
            for z in js:
                if k < k0: fill(z)
                else: openp.append((z, 1 if k < k1 else 2)); places[z] = 2
            if taken[e][v]: raise RuntimeError('front hit')
            taken[e][v] = True; fr[e] = v+1
            if last is not None and not newpiece: assert places[pl] == 0, 'place twice'; places[pl] = 1
            if p in st:
                if zk is not None: zoneslots[zk].append((e, v))
                elif p in gset: greedy[e][v] = True
                else: stock[e][v] = True
            if zk is not None: zonenum[zk][e].append(v)
            last, lastpl = v, pl; nn += 1
            maxD = max(maxD, abs(fr[0]-fr[1]))
    Tl, Th = [int(np.flatnonzero(~taken[e])[0]) for e in (0, 1)]
    assert not taken[0][Tl:].any() and not taken[1][Th:].any(), 'a far node beyond the corner'
    assert (places[:Tl+Th-1] > 0).all() and not (places[Tl+Th-1:] > 0).any(), 'places'
    for e in (0, 1):
        f = np.array(far[e])/T
        assert not ((f > .04) & (f <= .05)).any() and not ((f > .54) & (f <= .82)).any() and f.max() < .95, 'far node in a zone'
    return dict(T=T, Tl=Tl, Th=Th, maxD=maxD, H=[[z for z, a in openp if a == i] for i in (1, 2)], M=len(openp),
                S=[np.flatnonzero(stock[e]) for e in (0, 1)], zs=zoneslots, zn=zonenum, far=far, farb=int(farb.max()), left=greedy)

def cloud(c, kap=.05, levels=6):
    """rho at the two ends on a grid of u, the recursion (5.3) of the page (sharp stages: labels cut at s/2)"""
    T, Tl, Th = c['T'], c['Tl'], c['Th']; off = (Tl, Th)
    us = [int(.004*T)]
    while us[-1] < T*2**levels: us.append(max(us[-1]+1, int(us[-1]*(1+kap/3))))
    us = np.array(us); nS = len(c['S'][0])+len(c['S'][1])
    part = np.zeros((2, len(us)))
    for e in (0, 1):
        for i in (0, 1):
            H = np.sort(np.array(c['H'][i])); zn = np.sort(np.array(c['zn'][i][1-e])); tot = len(c['zn'][i][0])+len(c['zn'][i][1])
            y = us+off[e]; assert zn[-1]-zn[0]+1 == len(zn), 'hole in a zone'
            part[e] += (np.searchsorted(H, y+zn[-1], 'right')-np.searchsorted(H, y+zn[0], 'left'))/tot
    s = [.008*T]
    while s[-1] < us[-1]*1.1: s.append(s[-1]*(1+kap))
    s = np.array(s); rb = np.zeros(len(s)); rho = part.copy(); third = np.zeros((2, len(us))); done = 0
    dep = [np.sort(off[e]-c['S'][e]) for e in (0, 1)]
    j = 0
    for a, u in enumerate(us):
        while j < len(s)-1 and s[j+1]/2 <= us[max(a-1, 0)]:            # stage j is known: mean of rho on [s_j/2, s_{j+1}/2)
            t = np.linspace(s[j]/2, s[j+1]/2, 9)[:-1]
            rb[j] = np.interp(t, us[:a], rho[:, :a].mean(0)).mean(); j += 1
        for e in (0, 1):
            z = u-dep[1-e]; z = z[z >= s[0]]
            if len(z): third[e][a] = rb[np.searchsorted(s, z, 'right')-1].sum()/nS; rho[e][a] += third[e][a]
    return us, rho, third, s, rb, nS

def rotations(g, K, m, shape, rule, base):
    """other rotations in one zone only: is H1 shifted as a whole (zone 0), is H2 unchanged (zone 1)?"""
    a = corner(g, K, m, shape, rule, 7*m+g, rot0=5)
    A, B = a['H'][0], base['H'][0]
    sh = A[0]-B[0]; ok1 = len(A) == len(B) and all(x-y == sh for x, y in zip(A, B))
    b = corner(g, K, m, shape, rule, 7*m+g, rot=6)
    same = all(b['zn'][i] == base['zn'][i] for i in (0, 1))
    return 'zone R0 thrown again: H1 %s by %d; zone R thrown again: H2 %s, zone numbers %s' % (
        'shifted as a whole' if ok1 else 'NOT a shift', sh, 'the same' if b['H'][1] == base['H'][1] else 'CHANGED', 'the same' if same else 'CHANGED')

if __name__ == '__main__':
    print('low against high, for the mean density rho of the cloud; T times the largest difference should stay bounded')
    print('g   K  T        shape    rule    |Tl-Th| fronts  M*g/T far/block | third part: diff*T diff*g^2 | whole: diff*T  max rho*g*(T+u)/T')
    for shape, g, K, ms in (('random', 51, 48, (6400, 12800, 25600)), ('parity', 101, 50, (6400, 12800)), ('crowded', 151, 60, (6400,)), ('random', 201, 100, (6400,))):
        for m in ms:
            for rule in ('pairs', 'altern'):
                try: c = corner(g, K, m, shape, rule, 7*m+g)
                except (RuntimeError, AssertionError) as err: print(g, K, m*g//2, shape, rule, 'FAILED:', err); continue
                us, rho, th, s, rb, nS = cloud(c); T = c['T']
                d3 = abs(th[0]-th[1]).max(); d = abs(rho[0]-rho[1]).max(); lev = (rho.mean(0)*g*(T+us)/T).max()
                print('%-3d %-2d %-8d %-8s %-7s %5d %7d %7.2f %6d    | %12.1f %9.4f     | %8.1f %10.2f' %
                      (g, K, T, shape, rule, abs(c['Tl']-c['Th']), c['maxD'], c['M']*g/T, c['farb'], d3*T, d3*g*g, d*T, lev)); sys.stdout.flush()
                if rule == 'pairs' and g > 150:      # smaller g: C*T/g is not below 0.01T, see section 5
                     print('   ', rotations(g, K, m, shape, rule, c)); sys.stdout.flush()
