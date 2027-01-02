#!/usr/bin/env python3
"""Routes B and C with the new start, carried out with numbers only (no tree).

Route B: start 'v=R0, z=L0, t=R1, u=L2, f=L1' with one spare at t; feeders on low sites; some
places already paid by edges from sites to the nodes on the right of the start ("prepaid").
Route C: the first path begins at v; prepaid places; the parity shift before a chosen node.
Tested at the end: places 0..S-1 once each, ends filled, numbers different, offers left."""
import random

def route_b(rng, L=32, S=200000):
    lam = 2 * L; eps_m = 40000     # far smaller steps than in the proof, so that S can be small
    R, Lft, paid = {0: 'v', 1: 't'}, {0: 'z', 1: 'f', 2: 'u'}, {}
    def pay(h, who): assert h not in paid, ('twice', h, who, paid[h]); paid[h] = who
    pay(0, 'vz'); pay(1, 'zt'); pay(2, 'vu')
    X = 1
    feeders = [1]; k = 1; sites = []
    for r in range(2, 6):                            # site numbers X + multiples of lam
        for _ in range(rng.randint(1, 2)):
            sites.append(X + k * lam + (lam // 2 + 1 if k == 3 else 0)); k += 1
        feeders.append(sites[-1])
    for a in sites: Lft[a] = 'site'
    pre = {}
    for a in sites:                                   # some sites are next to v (R0) or t (R1)
        c = rng.choice([None, 0, 1])
        if c is not None and a + c < S: pre[a + c] = a
    for h in pre: pay(h, 'prepaid')
    spare = {0: 1}                                    # spares left at the i-th centre
    vpos = {0: 1}                                     # slot of the 0-th "centre": t on right 1
    used0 = False; i = 1; cen = 1; jumps = []; y = 2; fi = 0; xs = []; fillers = 0
    change = sorted(rng.sample(range(eps_m, S - eps_m, eps_m), min(len(feeders) - 1, 3)))
    while True:
        h = y + feeders[fi]
        if change and y == change[0]:
            change.pop(0); old = feeders[fi]; fi += 1; new = feeders[fi]
            for h in range(y + old, y + new):         # the jump
                if h >= S or h in paid: continue
                for c in range(1, i):
                    if c % 3 and spare.get(c, 0) and vpos[c] <= y / 2:
                        g = h - vpos[c]
                        if g not in Lft and all(abs(g - q) >= L for q in jumps):
                            Lft[g] = 'jump'; jumps.append(g); spare[c] -= 1; pay(h, 'jump'); break
                else: raise AssertionError('no spare for a jump')
            h = y + feeders[fi]
        if y >= S - X: break
        if h >= S or h in paid: R[y] = 'filler'; fillers += 1; y += 1; continue
        if y >= L * i and y < L * i + L // 4 and i not in vpos:
            j = 3 * i // 4; x = h - vpos[j]
            if x not in Lft and all(abs(x - q) >= 1 for q in jumps) and spare.get(j, 0) >= 1:
                vpos[i] = y; spare[i] = 2; spare[j] -= 1; Lft[x] = 'x'; xs.append(x); pay(h, 'fresh'); R[y] = 'centre'; y += 1; i += 1
                continue
        assert not (y >= L * i + L // 4 and i not in vpos), 'window missed'
        R[y] = 'fed'; pay(h, 'fed'); y += 1
    assert sorted(paid) == list(range(S)), [h for h in range(S) if h not in paid][:5]
    assert sorted(R) == list(range(S - X)) and all(a in Lft for a in range(X))
    off = [c for c in range(1, i) if c % 3 and spare[c] >= 1 and vpos[c] < S / 5]
    worst = 0
    for j in range(0, S // 10, 97):
        worst = max(worst, sum(1 for c in off if S + j - vpos[c] in Lft) / len(off))
    assert worst <= .5
    return fillers

def route_c(rng, Lam=2, ell=5200, t=30, variant=1, npre=40):
    lam = ell // 2; X = lam * t
    R, Lft, paid = {}, {}, {}
    def pay(h, who): assert h not in paid, ('twice', h, who, paid[h]); paid[h] = who
    pre = set()
    while len(pre) < npre: pre.add(X + 60 * rng.randint(0, 200) + rng.choice([0, 1, 5, 33]))
    for h in pre: pay(h, 'prepaid')
    branch = {}                                       # left number -> spares left there
    paths = []
    if variant == 1: paths = [ell] * t; vspare = 1
    else: paths = [2 * ell] + [ell] * (t - 2); vspare = 1
    m = rng.randint(1, ell - 1) if variant == 2 else None      # the last even node on the path
    ahead = []; U = 0; fill = 0; x = y = 0; h = 0
    def separate(h):
        nonlocal vspare, U
        if variant == 1 and h == ell - 1: u = 0; vspare -= 1
        else:
            for u in sorted(branch):
                if branch[u] and u <= .3 * h and h - u not in R and h - u >= y and \
                   all(abs(h - u - q) >= Lam for q in ahead[-40:]): branch[u] = 0; break
            else: raise AssertionError('no spare at %d' % h)
        g = h - u; assert g not in R; R[g] = 'spare'; ahead.append(g); pay(h, 'sep'); U += 1
    for pi, plen in enumerate(paths):
        Lft[x] = (pi, 0); pos = 0
        def note(pos, x):
            if pi == 0 and variant == 2:
                if pos > m: branch[x] = 1
            elif (pi > 0) and pos < 128 * Lam: branch[x] = 1
        note(0, x)
        while pos < plen - 1:
            h = x + y
            # the parity shift before node m: place h by v's spare, the empty number by a filler
            if variant == 2 and pi == 0 and pos == m - 1 and vspare:
                pay(h, 'shift'); vspare = 0; R[h] = 'spare'; ahead.append(h); fill += 1
                if pos % 2 == 0: R[y] = 'filler'; y += 1
                else: x += 1; Lft[x] = 'filler'
                # a right node goes on to the next left number
            h = x + y
            if pos % 2 == 0:                          # the path is on left x and goes right
                if y in R:
                    if h not in paid: separate(h)
                    y += 1; continue
                if h in paid: R[y] = 'filler'; fill += 1; y += 1; continue
                R[y] = (pi, pos + 1); pay(h, 'path'); pos += 1
                # next: left x+1 pays x+1+y
                yy = y
            if pos >= plen - 1: break
            if pos % 2 == 1:
                if variant == 2 and pi == 0 and pos == m - 1 and vspare:
                    hh = x + 1 + yy
                    pay(hh, 'shift'); vspare = 0; R[hh] = 'spare'; ahead.append(hh); fill += 1
                    x += 1; Lft[x] = 'filler'
                hh = x + 1 + yy
                while hh in paid:                     # prepaid: an extra filler on the left
                    x += 1; Lft[x] = 'filler'; fill += 1; hh = x + 1 + yy
                x += 1; Lft[x] = (pi, pos + 1); pay(hh, 'path'); pos += 1; y = yy + 1
                note(pos, x)
        # last node of the path is on the right at y; the next path starts at x+1
        if pi < len(paths) - 1:
            hh = x + 1 + y; y_old = y
            if hh not in paid:
                y += 1; h = hh
                separate(h)
                x += 1
            else: x += 1; y += 1
        else: Y = y + 1
    S = (x + 1) + Y
    miss = [h for h in range(x + Y) if h not in paid]
    assert not miss, miss[:5]
    assert all(a in Lft for a in range(x + 1)) and all(b in R for b in range(Y))
    assert U <= 4 * S / ell + 3
    return U, fill

if __name__ == '__main__':
    rng = random.Random(1)
    f = [route_b(rng) for _ in range(60)]
    print('route B: 60 runs, S = 200000, all items hold; fillers at most', max(f))
    for var in (1, 2):
        r = [route_c(rng, variant=var) for _ in range(60)]
        print('route C, variant %d: 60 runs, S about 156000, all places paid once; separate payments at most %d, fillers at most %d'
              % (var, max(a for a, _ in r), max(b for _, b in r)))
