# For stacks and balanced big sides at extreme sizes: the length of [0,|N|] not reached (interval sets), against
# sigma* + W and the smallest end stretch; then constructions checked at endpoints of the sets and random places.
import random, sys
from ref16 import *

def shapes(step, ratio, gap, order='down'):
    """named shapes; all of height H at most; returns (name, N, smallest end stretch, sigma*)"""
    nm = []
    def sizes(k, extraH):
        hh = k + extraH
        W = Q(8)**hh; s0 = gap*100*Q(8)**hh*W
        Ss = [s0*Q(step)**i for i in range(k)]          # top to bottom
        if order == 'up': Ss = Ss[::-1]
        X = 100*Q(8)**hh*max(Ss)
        return Ss, X, hh
    def tower(Ss, bottom, wtop):
        """marked junctions with sizes Ss (top first), parent stretches wtop*8^i, over bottom(w)"""
        def rec(i, w):
            if i == len(Ss): return bottom(w)
            return J(Leaf(Ss[i]), rec(i + 1, 8*w), w, marked=True)
        return rec(0, wtop)
    for k in (1, 2, 3, 5):
        Ss, X, hh = sizes(k, 0); nm.append(('%d S over a stretch' % k, tower(Ss, lambda w: Leaf(X), 1), Ss))
        Ss, X, hh = sizes(k, 1); Y = X*Q(10)/29
        nm.append(('%d S over (X,Y)' % k, tower(Ss, lambda w: J(Leaf(X), Leaf(Y), w), 1), Ss))
    for k in (1, 2, 3):
        # balanced: k marked over (Q1,Q2), Q's themselves stacks with bigger S below
        for qk in (1, 2):
            Ss, X, hh = sizes(k + qk, 2); top, low = Ss[:k], Ss[k:]
            def q(w, X_):
                return tower(low, lambda u: J(Leaf(X_), Leaf(X_*ratio), u), w)
            def bal(w):
                q1 = q(8*w, X)
                q2 = q(8*w, X/Q(29, 10)*Q(11, 10))
                return J(q1, q2, w)
            nm.append(('%d S over two stacks of %d S' % (k, qk), tower(top, bal, 1), Ss))
    return nm

def run(step, ratio, gap, order, samples, seed):
    rng = random.Random(seed)
    for nm, N, Ss in shapes(step, ratio, gap, order):
        memo.clear()
        G = places(N, MU, 0, 1); lost = N.size - length(G)
        W = max(w for w in allw(N)); sstar = sum(Ss) + W
        ell = min(leaves(N, marked=False))
        pts = []
        for a, b in G: pts += [a, b, (a + b)/2]
        rng.shuffle(pts); pts = pts[:samples] + [G[0][0], G[-1][1]]
        for a, b in rng.sample(G, min(len(G), samples//4)): pts.append(a + (b - a)*Q(rng.randrange(1000), 1000))
        for _ in range(samples//4):
            z = Q(rng.randrange(int(N.size)))
            if has(G, z): pts.append(z)
        bad = {}; how = {}
        for z in pts:
            try: verify(N, z)
            except Fail as e: bad[str(e)[:30]] = bad.get(str(e)[:30], 0) + 1
        print('%-28s lost/(sigma*+W) %8.2f  lost/|N| %.2e  lost/smallest end %.2e  intervals %4d  built %d/%d %s' % (
            nm, float(lost/sstar), float(lost/N.size), float(lost/ell), len(G), len(pts) - sum(bad.values()), len(pts),
            bad or ''), flush=True)
def allw(N):
    if N.leaf: return []
    return [N.w] + allw(N.A) + allw(N.B)
def leaves(N, marked):
    if N.leaf: return [N.size]
    if N.marked: return leaves(N.B, marked)
    return leaves(N.A, marked) + leaves(N.B, marked)

if __name__ == '__main__':
    for step, ratio, gap, order in ((8, Q(10, 29), 1, 'down'), (8, 1, 1, 'down'), (10**4, Q(10, 29), 1, 'down'),
                                    (8, Q(10, 29), 10**6, 'down'), (1, Q(10, 29), 1, 'down'), (8, Q(10, 29), 1, 'up')):
        print('--- step %s, Y/X in a stack %s, smallest S %s x its least, sizes grow %s' % (step, ratio, gap, order))
        run(step, ratio, gap, order, int(sys.argv[1]) if len(sys.argv) > 1 else 40, 1)
