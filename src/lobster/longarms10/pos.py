# pos.py: LONG_ARMS_10.md.  The EXACT set Pos(N) of root positions of page eight's rule, as a union of intervals
# (rational-free: integers, lengths in units), including every free-root place in the root block, and optionally the
# mirrored line of the other branch.
import random
def norm(a):
    a = sorted(i for i in a if i[0] <= i[1]); out = []
    for l, r in a:
        if out and l <= out[-1][1]:
            if r > out[-1][1]: out[-1] = (out[-1][0], r)
        else: out.append((l, r))
    return out
def inter(a, b):
    i = j = 0; out = []
    while i < len(a) and j < len(b):
        l = max(a[i][0], b[j][0]); r = min(a[i][1], b[j][1])
        if l <= r: out.append((l, r))
        if a[i][1] < b[j][1]: i += 1
        else: j += 1
    return out
def shift(a, d): return [(l+d, r+d) for l, r in a]
def refl(a, c): return [(c-r, c-l) for l, r in reversed(a)]      # x -> c - x
class Leaf:
    h = 0
    def __init__(s, size): s.size = size; s.w = 0
class J:
    def __init__(s, X, Y, w): s.kids = (X, Y); s.w = w; s.size = X.size + Y.size + w; s.h = 1 + max(X.h, Y.h)
def pos(N, m, mu, memo, mirror):
    """set of t for which N builds with root on top at t, free points at least m inside; m = mu + w above"""
    key = (id(N), m)
    if key in memo: return memo[key]
    s = N.size
    if N.h == 0:
        out = norm([(m, (s-m)//2), ((s+m+1)//2, s-m), (s, s)])
    else:
        X, Y = N.kids; w = N.w; out = []
        for P, F in ((X, Y), (Y, X)):
            tP = pos(P, m+w, mu, memo, mirror)
            fr = free(F, m+w, mu, memo, mirror)
            # above: z = t+w, x = P - t + w
            out += shift(inter(tP, refl(fr, P.size + w)), w)
            # below: z = F + t + w, x = F - t
            out += shift(inter(tP, refl(fr, F.size)), F.size + w)
        out = norm(out)
    memo[key] = out; return out
def free(F, m, mu, memo, mirror):
    if F.h == 0: return norm([(m, F.size-m)])
    base = pos(F, m, mu, memo, mirror)
    fr = norm([(l - F.w + m, r - m) for l, r in base]) if F.w >= 2*m else []
    if mirror: fr = norm(fr + refl(fr, F.size))
    return fr
def gaps(a, size):
    g = []; x = 0
    for l, r in a:
        if l > x: g.append((x, l))
        x = r
    if x < size: g.append((x, size))
    return g
def stats(N, mu, mirror):
    a = pos(N, mu, mu, {}, mirror)
    g = gaps(a, N.size)
    return sum(r-l for l, r in a)/N.size, len(g), max((r-l for l, r in g), default=0)
def sym(H, leaf, ws):                      # complete, all equal; ws[h] = parent stretch at height h
    N = Leaf(leaf)
    for h in range(1, H+1): N = J(N, N, ws[h])
    return N
def rand(h, rng, ws, l, ratio):
    if h == 0: return Leaf(rng.randrange(l, int(l*ratio)))
    while True:
        X = rand(h-1, rng, ws, l, ratio); Y = rand(rng.randrange(max(0, h-2), h), rng, ws, l, ratio)
        if max(X.size, Y.size) <= 2.9*min(X.size, Y.size): return J(X, Y, ws[h])
