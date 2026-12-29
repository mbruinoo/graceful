# LONG_ARMS_12.md part B (coarse).  Bottom-up: complete skeletons, end stretches 1, every parent stretch w.
# Keeps, per height, one labelling per root-position bin (widest margin seen) and joins pairs of them by cut.py's
# orders.  Unlike cut2.py it enforces condition (c) of page six on every piece: not two free ends, two pinned ends at
# opposite rims; a branch used as the second (root set free) must have no free end in its root block.
# usage: python3 grow.py w heights seconds_per_height [nocut] [noc] [three]
import sys, random, time, collections
from fractions import Fraction as Q
sys.path.insert(0, '../longarms6'); sys.path.insert(0, '../longarms9'); sys.path.insert(0, '../longarms10')
import ride, cut
from moves import match
def _new(S, ln, junction=False):                  # integer lengths (all grids divide the unit): about 5x faster
    i = next(ride.ids); assert ln == int(ln), ln; S['ln'][i] = int(ln)
    if junction: S['junction'].add(i)
    return i
def _lows(S):
    lo, x = {}, 0
    for b in S['order']: lo[b] = x; x += S['ln'][b]
    return lo, x
ride.new, ride.lows = _new, _lows
U = 96000
def ends(Z):
    d = collections.defaultdict(dict)
    for _, x, y in Z['edges']:
        for e in (x, y):
            assert e[2] not in d[e[0]] or e[0] in Z['junction'], 'end used twice'
            d[e[0]][e[2]] = e[1]
    return d
def usable(Z):
    """(usable with root on top, usable with root free); None if (c) fails"""
    d = ends(Z); R = Z['root']
    for b in Z['order']:
        if b in Z['junction']: continue
        k = dict(d.get(b, {}))
        if b == R:
            assert 1 not in k
            other = k.get(0)
            return_free = other != 'free'
            k[1] = 'top'
        v = list(k.values())
        if v.count('free') == 2: return None
        if len(v) == 2 and 'free' not in v and v[0] == v[1]: return None
    return True, d.get(R, {}).get(0) != 'free'
def main(w, H, sec, nocut, noc, three=False):
    rng = random.Random(1); size = U; w = int(w*U)
    level = []                                   # stored (Z, freeok) of height h-1
    for k in range(1, 96):
        S = ride.stretch(size, k*U//96)
        if S: level.append((S, False))
    if three:
        from three import stretch3
        for k in range(1, 96):
            t = k*U//96; a = U//200
            if 3*a <= t <= U - 2*a: level.append((stretch3(U, t, a), False))
    level.append((ride.whole(size), True))
    frees = [ride.whole(size)]
    for h in range(1, H+1):
        total = size*2 + w; bins = 100; best = {}; kinds = collections.Counter()
        cut.SH = [] if nocut else [Q(j, 80 if h == 1 else 12) for j in range(1, 80 if h == 1 else 12)]
        Ps = [S for S, _ in level]; t0 = time.time(); n = 0
        while time.time()-t0 < sec:
            P = rng.choice(Ps); F = rng.choice(frees); n += 1
            for name, Z in cut.cands(ride.copy(P), ride.copy(F), w):
                z = ride.rootpos(Z); b = min(int(z*bins/total), bins-1)
                if b in best and best[b][0] >= U//100: continue
                Z['edges'] = [list(e) for e in Z['edges']]
                if not match(Z): continue
                try: m = ride.check(Z)[1]
                except AssertionError: continue
                if m < U//200: continue
                u = (True, True) if noc else usable(Z)
                if u is None: continue
                if b not in best or m > best[b][0]: best[b] = (m, Z, u[1]); kinds[name.split(',')[0]] += 1
                if time.time()-t0 > sec: break
        got = sorted(best); runs = []
        for b in got:
            if runs and b == runs[-1][1]+1: runs[-1][1] = b
            else: runs.append([b, b])
        nf = sum(best[b][2] for b in got)
        print('w=%s height %d: %.2f of root positions (%d also usable as second branch), %d joins tried; runs %s' %
              (w/U, h, len(got)/bins, nf, n, [(a/100, (b+1)/100) for a, b in runs if b-a >= 1][:12]), flush=True)
        level = [(best[b][1], best[b][2]) for b in got]
        frees = [best[b][1] for b in got if best[b][2]]
        if not level or not frees: print('  stops: no %s' % ('labelling' if not level else 'free branch')); return
        size = total
if __name__ == '__main__':
    w = Q(sys.argv[1]); main(w, int(sys.argv[2]), float(sys.argv[3]), 'nocut' in sys.argv, 'noc' in sys.argv, 'three' in sys.argv)
