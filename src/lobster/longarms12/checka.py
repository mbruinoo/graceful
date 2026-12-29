# Checks of LONG_ARMS_12.md section 2.  Page ten's exact sets (../longarms10/pos.py), with an end stretch given the
# places [m, s - m] (two pieces, ../longarms10, and three pieces, section 1).
#   CLAIM at every junction: lost ends at most 5W; kind F has no other hole; kind N's other holes lie within 7W of
#   its middle.  usage: python3 checka.py
import sys, random
sys.path.insert(0, '../longarms10')
import pos as P
W = 10**12
old = P.pos
def fullpos(N, m, mu, memo, mirror):
    if N.h == 0: return [(m, N.size - m), (N.size, N.size)]
    return old(N, m, mu, memo, mirror)
P.pos = fullpos
def mk(h, kind, size, rng, ctl):
    """branch of kind E, F, N; None if the sizes do not fit"""
    if kind == 'E':
        if size < 400*W: return None
        N = P.Leaf(int(size)); N.kind = 'E'; return N
    if h < 1: return None
    w = W // 4**(h-1); T = int(size) - w
    lower = ['E'] + (['F']*6 if h >= 2 else []) + (['N']*6 if h >= 3 else [])
    if kind == 'F':
        S = int(rng.choice((T/2.25, (T-50*W)/2, rng.uniform(T/2.25, (T-50*W)/2))))
        d = T - 2*S
        if not (50*W <= d <= S/4): return None
        kids = [mk(h-1, rng.choice(lower), S, rng, ctl), mk(h-1, rng.choice(lower), T-S, rng, ctl)]
    else:
        d = rng.choice((0, W//2, W, 3*W, 5*W, 8*W, 11*W, 12*W, 30*W, 50*W-2, int(rng.uniform(0, 49*W))))
        if ctl in ('NN0', 'zero'): d = 0
        S = (T - d)//2
        holeless = ['E'] + (['F']*3 if h >= 2 else [])
        ks, kb = rng.choice(holeless), rng.choice(holeless)
        if ctl == 'NN0': ks = kb = 'N'
        kids = [mk(h-1, ks, S, rng, 'zero' if ctl == 'NN0' else None), mk(h-1, kb, T-S, rng, 'zero' if ctl == 'NN0' else None)]
    if None in kids: return None
    N = P.J(kids[0], kids[1], w); N.kind = kind; return N
def test(N, mu, above, memo, bad, stat):
    if N.h == 0: return
    a = P.pos(N, mu+above, mu, memo, False)
    for l, r in P.gaps(a, N.size):
        if r <= 5*W or l >= N.size-5*W:
            stat[0] = max(stat[0], (r if r <= 5*W else N.size-l)/W); continue
        if N.kind == 'N' and 2*l >= N.size-14*W and 2*r <= N.size+14*W:
            stat[1] = max(stat[1], max(N.size/2-l, r-N.size/2)/W); continue
        bad.append((N.kind, l/W, r/W, N.size/W)); break
    for c in N.kids: test(c, mu, above+N.w, memo, bad, stat)
def run(H, n, seed, kind, ctl=None):
    rng = random.Random(seed); done = tried = nbad = 0; stat = [0, 0]
    while done < n and tried < 500*n:
        tried += 1
        N = mk(H, kind, rng.uniform(900, 1300)*W*2.2**(H-1), rng, ctl)
        if N is None: continue
        bad = []; test(N, W//4**(H-1)//20, 0, {}, bad, stat); done += 1; nbad += bool(bad)
    return nbad, done, stat
if __name__ == '__main__':
    for H in (1, 2, 3, 4, 5, 6):
        for kind in ('F', 'N'):
            b, d, st = run(H, 3000, 100+H, kind)
            print('height %d, root %s: %d of %d trees break it; widest end %.2f W, hole reach %.2f W' % (H, kind, b, d, st[0], st[1]), flush=True)
    for H in (3, 5):
        b, d, st = run(H, 40, H, 'N', 'NN0')
        print('CONTROL two equal N branches, height %d: %d of %d trees break it' % (H, b, d), flush=True)
    P.pos = old
    b, d, st = run(1, 40, 7, 'N', 'zero')
    print('CONTROL equal end stretches without the three-piece places, height 1: %d of %d trees break it' % (b, d))
