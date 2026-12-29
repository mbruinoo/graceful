# check.py: LONG_ARMS_10.md section 2.  CLAIM: with W the largest parent stretch and, at every junction, S <= B the two
# branch lengths, (1) B - S >= 6W, (2) B <= 2S - 10W, (3) if S is an end stretch B <= 1.5S - 6W, parent stretches at
# least 4 times the one above, every end stretch >= 100W:  at EVERY junction the set Pos (page eight's margins) is all
# of [a, |N| - b] with a, b <= 3W.  Exact integer interval arithmetic.  Controls: each condition broken must give holes.
import random
from pos import *
from add import leaves
W = 10**12
def interval_ok(N, mu, above, memo, bad):
    """check every junction of the tree"""
    if N.h == 0: return
    a = pos(N, mu + above, mu, memo, False)
    if not (len(a) >= 1 and len(gaps(a, N.size)) <= 2 and all(l == 0 and r <= 3*W or r == N.size and r-l <= 3*W for l, r in gaps(a, N.size))):
        bad.append((N.h, len(a)))
    for c in N.kids: interval_ok(c, mu, above + N.w, memo, bad)

def make(h, size, rng, H, mode):
    """a tree of height exactly-or-less h whose total length is about `size`; returns None if the conditions cannot be met"""
    if h == 0: return Leaf(size)
    w = W // 4**(h - 1) if mode != 'w4' else W
    T = size - w
    h2 = max(0, h - 1 - (rng.random() < .3))
    for _ in range(30):
        leafsmall = h - 1 == 0 or h2 == 0
        hi = 1.5 if leafsmall else 2.0
        if mode == 'ratio2': r = rng.uniform(2.3, 2.7)
        elif mode == 'ratio15': r = rng.uniform(1.6, 1.9); hi = 2
        else:
            r = rng.choice((1.0, hi)) if rng.random() < .5 else rng.uniform(1, hi)
        S = int(T/(1+r)); B = T - S
        if mode == 'equal': S = T//2; B = T - S
        elif mode in ('ok', 'w4'):
            if rng.random() < .5: B = S + 6*W; T2 = S + B; S = (T - 6*W)//2; B = T - S
            if B - S < 6*W: S -= 3*W; B += 3*W
            if B > 2*S - 10*W: B = 2*S - 10*W; S = S
        hs, hb = (h2, h-1) if rng.random() < .7 else (h-1, h2)
        X = make(hs, S, rng, H, mode); Y = make(hb, B, rng, H, mode)
        if X is None or Y is None: return None
        small, big = sorted((X, Y), key=lambda t: t.size)
        if mode in ('ok', 'w4'):
            d = big.size - small.size
            if d < 6*W or big.size > 2*small.size - 10*W or (small.h == 0 and big.size > 1.5*small.size - 6*W): continue
        if min(X.size if X.h == 0 else 10**30, Y.size if Y.h == 0 else 10**30) < 100*W: continue
        return J(X, Y, w)
    return None

def run(mode, H, trees, seed):
    rng = random.Random(seed); done = 0; bad = []; big = 0
    while done < trees:
        N = make(H, int(rng.uniform(150, 400)*W*(2.3**H)), rng, H, mode)
        if N is None: continue
        ws = W if mode == 'w4' else W//4**(H-1)
        before = len(bad); interval_ok(N, ws//20, 0, {}, bad); big += len(bad) > before; done += 1
    return big, len(bad)
if __name__ == '__main__':
    for H in (1, 2, 3, 4, 5, 6, 7, 8):
        print('height %d: conditions met: %d of %d trees with a junction that is not an interval' % (H, run('ok', H, 200 if H < 6 else 40, H)[0], 200 if H < 6 else 40), flush=True)
    for mode, what in (('equal', 'equal branches'), ('ratio2', 'ratio 2.3 to 2.7'), ('ratio15', 'ratio 1.6 to 1.9, also over an end stretch'), ('w4', 'equal parent stretches at every level')):
        for H in (1, 4, 6):
            print('CONTROL %s, height %d: %d of 40 trees with holes' % (what, H, run(mode, H, 40, H)[0]), flush=True)
