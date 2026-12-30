# Balanced big sides whose two stacks are unlike: different depths, different small sizes, |Q1| = 2.9 |Q2| almost
# exactly; and stacks of 8 levels.  Same checks as scan.py.
import random
from scan import *

def tower(Ss, bottom, w):
    if not Ss: return bottom(w)
    return J(Leaf(Ss[0]), tower(Ss[1:], bottom, 8*w), w, marked=True)

def go(label, N, Ss, samples=60):
    rng = random.Random(2); memo.clear(); G = places(N, MU, 0, 1); W = max(allw(N))
    pts = [p for a, b in G for p in (a, b, (a + b)/2, a + (b - a)*Q(rng.randrange(1000), 1000))]
    rng.shuffle(pts); pts = pts[:samples] + [G[0][0], G[-1][1]]
    bad = {}
    for z in pts:
        try: verify(N, z)
        except Fail as e: bad[str(e)[:30]] = bad.get(str(e)[:30], 0) + 1
    print('%-52s lost/(sigma*+W) %6.2f built %d/%d %s' % (label, float((N.size - length(G))/(sum(Ss) + W)),
          len(pts) - sum(bad.values()), len(pts), bad or ''), flush=True)

H = 9; W = Q(8)**H; s0 = 100*Q(8)**H*W
S = [s0*8**i for i in range(9)]                       # S[0] smallest
X = 100*Q(8)**H*S[-1]
def pair(a, b): return lambda w: J(Leaf(a), Leaf(b), w)
for k in (1, 2):
  for low1, low2 in (([], [S[6], S[7]]), ([S[2]], [S[3], S[4], S[5]]), ([S[6]], [S[2], S[3]]), ([S[3], S[5]], [])):
    top = [S[0]] if k == 1 else [S[0] // 1, S[0]*8]
    low1_, low2_ = low1, low2                             # all at least 8 times the S above
    for r in (Q(29, 10) - Q(1, 1000), Q(1)):
      def bal(w, low1=low1_, low2=low2_, r=r):
          q1 = tower(low1, pair(X, X), 8*w); base = q1.size - 8*w
          x2 = X/r
          return J(q1, tower(low2, pair(x2, x2), 8*w), w)
      N = tower(top, bal, 1)
      go('k=%d, stacks of %d and %d, big/small %.3f' % (k, len(low1), len(low2), float(r)), N,
         top + low1_ + low2_)
# one deep stack: eight lopsided levels over (X, X/2.9) and over one stretch
for nm, b in (('8 S over (X, X/2.9)', pair(X, X*Q(10, 29))), ('8 S over a stretch', lambda w: Leaf(X))):
    go(nm, tower(S[:8], b, 1), S[:8])
