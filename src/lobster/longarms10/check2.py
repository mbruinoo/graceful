# check2.py: LONG_ARMS_11.md.  Three kinds of branch: E end stretch; F junction with no interior hole; N junction whose
# branches are nearly equal (one hole near its middle).  W = largest parent stretch, S <= B the branch lengths.
#   differ:       50W <= B - S <= S/4, any kinds            -> F
#   nearly equal: B - S < 50W, one branch F, other F or E   -> N
# CLAIM at every junction: lost ends at most 5W; F has no other hole; N's other holes lie within 11W of its middle.
import random
from pos import *
W = 10**12
def ok_holes(N, a):
    for l, r in gaps(a, N.size):
        if r <= 5*W or l >= N.size - 5*W: continue            # within 5W of an end
        if N.kind == 'N' and l >= N.size/2 - 11*W and r <= N.size/2 + 11*W: continue
        return False
    return True
def check_tree(N, mu, above, memo, bad):
    if N.h == 0: return
    if not ok_holes(N, pos(N, mu+above, mu, memo, False)): bad.append(N.kind)
    for c in N.kids: check_tree(c, mu, above + N.w, memo, bad)
def junction(X, Y, w, kind):
    N = J(X, Y, w); N.kind = kind; return N
def make(h, kind, size, rng, H, stats):
    """a branch of the asked kind, height at most h (0 only for E), total about `size`"""
    if kind == 'E': N = Leaf(int(size)); N.kind = 'E'; return N
    if h < 1 or (kind == 'N' and h < 2): return None
    w = W // 4**(h-1); T = size - w
    lower = ['E'] + (['F'] if h >= 2 else []) + (['N'] if h >= 3 else [])
    if kind == 'F':
        d = rng.choice((50*W, None))
        S0 = T/2.25 if rng.random() < .25 else rng.uniform(T/2.25, (T - 50*W)/2)
        d = T - 2*S0
        if d < 50*W: d = 50*W
        if rng.random() < .25: d = 50*W
        S = int((T - d)/2); B = int(T - S)
        d = B - S
        if not (50*W <= d <= S/4): return None
        ks, kb = rng.choice(lower), rng.choice(lower)
    else:
        d = 0 if stats else rng.choice((0, W, 5*W, 12*W, 30*W, 49*W, int(rng.uniform(0, 49*W))))
        S = int((T - d)/2); B = int(T - S)
        ks, kb = 'F', rng.choice(('F', 'E') if h >= 2 else ('E',))
        if rng.random() < .5: ks, kb = kb, ks
        if stats == 'badN':  ks, kb = 'F', 'N'
        if stats == 'badEE': ks, kb = 'E', 'E'
    deeper = 'zero' if stats == 'badN' else None              # the N child of the control has equal branches too
    X = make(h-1, ks, S, rng, H, None); Y = make(h-1, kb, B, rng, H, deeper)
    if X is None or Y is None: return None
    return junction(X, Y, w, kind)
def run(H, trees, seed, kind, bad_mode=None):
    rng = random.Random(seed); done = tried = 0; badtrees = badj = 0
    while done < trees and tried < 200*trees:
        tried += 1
        N = make(H, kind, rng.uniform(900, 1100)*W*2.2**H, rng, H, bad_mode)
        if N is None: continue
        bad = []; check_tree(N, W//4**(H-1)//20, 0, {}, bad); done += 1; badtrees += bool(bad); badj += len(bad)
    return badtrees, done
if __name__ == '__main__':
    for H in (2, 3, 4, 5, 6, 7):
        for kind in ('F', 'N'):
            n = 150 if H < 6 else 40
            b, d = run(H, n, H, kind); print('height %d, root of kind %s: %d of %d trees with a junction breaking the claim' % (H, kind, b, d), flush=True)
    for mode, what in (('badN', 'nearly equal with one branch of kind N'), ('badEE', 'nearly equal end stretches')):
        for H in (3, 5):
            b, d = run(H, 40, H, 'N', mode); print('CONTROL %s, height %d: %d of %d trees with holes outside the claim' % (what, H, b, d), flush=True)
