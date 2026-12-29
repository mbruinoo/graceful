# Can a lopsided junction N = (S, B) stand as a branch under page twelve's junctions?  Page ten's exact sets, with N given
# Pos = [c, |N| - c] minus windows of half width h at |B| and at |B| - |S| (rows.py / hole.py), c = h = 8W.
import sys, random
sys.path.insert(0, '../longarms10')
import pos as P
W = 10**12
old = P.pos
def places(N, m, mu, memo, mirror):
    if getattr(N, 'lop', None):
        B, S = N.lop; h = 8*W; out = [(8*W, N.size - 8*W)]
        for mid in (B - S, B):
            out = P.inter(out, [(0, mid - h), (mid + h, N.size)])
        return out
    if N.h == 0: return [(m, N.size - m), (N.size, N.size)]
    return old(N, m, mu, memo, mirror)
P.pos = places
def lop(rng, size):
    S = int(rng.choice((rng.uniform(500*W, size/20), size/10, 500*W))); B = size - S - W//4
    N = P.J(P.Leaf(S), P.Leaf(B), W//4); N.lop = (B, S); return N
def run(kinds, D, n=3000, seed=1):
    rng = random.Random(seed); bad = 0; ex = None
    for i in range(n):
        A = int(rng.uniform(20000, 200000)*W); d = D(rng, A)
        kids = []
        for k, sz in zip(kinds, (A, A + d)):
            if k == 'L': kids.append(lop(rng, sz))
            else: kids.append(P.Leaf(sz))
        if rng.random() < .5: kids.reverse()
        w = W//16; N = P.J(kids[0], kids[1], w)
        a = P.pos(N, W//64, W//320, {}, False)
        g = [(l, r) for l, r in P.gaps(a, N.size) if r > 40*W and l < N.size - 40*W]
        if g:
            bad += 1; ex = ex or [(round((l - N.size/2)/W), round((r - N.size/2)/W), round(l/N.size, 3)) for l, r in g[:3]]
    return bad, n, ex
far = lambda rng, A: int(rng.uniform(50*W, A/4))
near = lambda rng, A: int(rng.uniform(0, 40*W))
for kinds in ('LE', 'LL'):
    for name, D in (('D in [50W, size/4]', far), ('D < 40W', near)):
        b, n, ex = run(kinds, D)
        print('branches %s, %s: %d of %d junctions with an interior hole' % (kinds, name, b, n), 'e.g. (from middle, share)' if ex else '', ex or '')
