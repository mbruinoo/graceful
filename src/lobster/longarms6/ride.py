# ride.py: LONG_ARMS_6.md section 2. Builds rough labellings (LONG_ARMS_3.md section 1) of binary skeletons of any height
# by the one rule of that section, in exact rational arithmetic, and checks every condition from scratch.
# A structure: order (block ids from the bottom of the line to the top), ln (block lengths), junction (ids of junction
# blocks), edges [boundary-above-block, end, end] with end = (block, 'bot'|'top'|'free', piece end 0|1), root = block id
# of the tree's root end; the root end is always on TOP of its block.
# usage: python3 ride.py H trees seed            build at 20 random root positions per skeleton of height H, check all
#        python3 ride.py cert H seed w1 file     one skeleton, one solution, written for realize.cpp
import sys, random
from fractions import Fraction as Q
from itertools import count
ids = count()

class Node:
    """end stretch of length `size`, or: two child trees joined at a junction, below a parent stretch of length w"""
    def __init__(s, size=None, kids=None, w=None):
        s.kids, s.w = kids, w
        s.size = size if kids is None else kids[0].size + kids[1].size + w

def new(S, ln, junction=False):
    i = next(ids); S['ln'][i] = Q(ln)
    if junction: S['junction'].add(i)
    return i

def lows(S):
    lo, x = {}, Q(0)
    for b in S['order']: lo[b] = x; x += S['ln'][b]
    return lo, x

def rootpos(S):
    lo, _ = lows(S); return lo[S['root']] + S['ln'][S['root']]

def check(S):
    """each boundary takes one edge, which crosses it and is centred on it; pinned ends at a rim, free ends strictly
    inside their block; two pinned ends both on the boundary.  Returns (total length, smallest free-end margin)."""
    lo, total = lows(S); L = S['ln']; at = {b: i for i, b in enumerate(S['order'])}; margin = total
    assert sorted(e[0] for e in S['edges']) == sorted(S['order'][:-1]), 'one edge per boundary'
    pt = lambda e: lo[e[0]] + (L[e[0]] if e[1] == 'top' else 0)
    for lv, x, y in S['edges']:
        if at[x[0]] > at[y[0]]: x, y = y, x
        assert at[x[0]] <= at[lv] < at[y[0]], 'edge does not cross its boundary'
        m = lo[lv] + L[lv]
        if 'free' not in (x[1], y[1]):
            assert pt(x) == m == pt(y), 'pinned ends not on the boundary'
        else:
            f, g = (x, y) if x[1] == 'free' else (y, x); assert g[1] != 'free', 'two free ends'
            p = 2*m - pt(g); d = min(p - lo[f[0]], lo[f[0]] + L[f[0]] - p)
            assert d > 0, 'free end outside its block'
            margin = min(margin, d)
    return total, margin

def empty(): return {'order': [], 'ln': {}, 'junction': set(), 'edges': [], 'root': None}

def whole(s):
    """an end stretch as one block: root end on top, or (free use) anywhere inside"""
    S = empty(); a = new(S, s); S['order'] = [a]; S['root'] = a; return S

def stretch(s, z):
    """an end stretch with its root end on top of its block at position z"""
    if z == s: return whole(s)
    if not 0 < z < s or 2*z == s: return None
    S = empty(); a = new(S, z); b = new(S, s - z); S['order'] = [a, b]; S['root'] = a
    if 2*z > s: S['edges'] = [[a, (a, 'free', 0), (b, 'top', 1)]]     # free point in A at 2z-s
    else:       S['edges'] = [[a, (a, 'bot', 0), (b, 'free', 1)]]     # free point in B at 2z
    return S

def copy(S):
    m = {b: next(ids) for b in S['ln']}
    return {'order': [m[b] for b in S['order']], 'ln': {m[b]: v for b, v in S['ln'].items()},
            'junction': {m[b] for b in S['junction']},
            'edges': [[m[lv], (m[x[0]],) + x[1:], (m[y[0]],) + y[1:]] for lv, x, y in S['edges']], 'root': m[S['root']]}

def join(P, F, w, above):
    """P: root end on top of its block A, no pinned-pinned edge across the gap above A.  F: root end free.
    Insert junction u and parent stretch R (length w) just above A, and put F's line above or below P's."""
    Z = {'order': [], 'ln': {**P['ln'], **F['ln']}, 'junction': P['junction'] | F['junction'], 'edges': [], 'root': None}
    A = P['root']; u = new(Z, 0, True); R = new(Z, w); i = P['order'].index(A)
    porder = P['order'][:i+1] + [u, R] + P['order'][i+1:]
    edges = [[R if e[0] == A else e[0], e[1], e[2]] for e in P['edges']]      # the edge of the gap above A moves up over R
    edges += [[A, (A, 'top', 1), (u, 'bot', 0)], [u, (u, 'bot', 0), (R, 'bot', 0)]]
    uf = [(u, 'bot', 0), (F['root'], 'free', 1)]
    if above: Z['order'] = porder + F['order']; edges += F['edges'] + [[porder[-1]] + uf]
    else:     Z['order'] = F['order'] + porder; edges += F['edges'] + [[F['order'][-1]] + uf]
    Z['edges'] = edges; Z['root'] = R
    return Z

def build(N, z, memo):
    """labellings (at most one per choice of which child is P and where F goes) of N with the root end at about z"""
    key = (id(N), z)
    if key in memo: return memo[key]
    memo[key] = []
    out = []
    if N.kids is None:
        S = stretch(N.size, z)
        if S: out = [S]
    else:
        X, Y = N.kids
        for P, F in ((X, Y), (Y, X)):
            for above in (True, False):
                t = z - N.w if above else z - N.w - F.size          # where P's root end has to be
                q = P.size - t if above else F.size - t             # where F's root end then has to be
                if not (0 <= t <= P.size and 0 < q < F.size + N.w): continue
                for TP in build(P, t, memo):
                    ta = rootpos(TP)
                    TF = buildfree(F, P.size - ta + N.w if above else F.size - ta, memo)
                    if TF is None: continue
                    Z = join(copy(TP), copy(TF), N.w, above)
                    try: check(Z)
                    except AssertionError: continue
                    out.append(Z); break
    memo[key] = out; return out

def buildfree(N, q, memo):
    """a labelling of N whose root end, set free, can be at position q: q strictly inside the root block"""
    if N.kids is None:
        return whole(N.size) if 0 < q < N.size else None
    key = ('free', id(N), q)
    if key in memo: return memo[key]
    memo[key] = None
    tried, todo = set(), [q + N.w/2, q + N.w/4, q + 3*N.w/4]
    while todo and len(tried) < 12:
        z = todo.pop(0)
        if z in tried or not 0 <= z <= N.size: continue
        tried.add(z)
        for S in build(N, z, memo):
            top = rootpos(S)
            if top - N.w < q < top: memo[key] = S; return S
            todo.append(z + q + N.w/2 - top)          # shorter stretches lower down shift the root; take that off
    return None

def randtree(h, rng, w, ratio=Q(29, 10)):
    """random binary skeleton of height h; end stretches 1..3; parent stretch of a height-k junction is w[k]"""
    if h == 0: return Node(size=Q(rng.randrange(1000, 3000), 1000))
    while True:
        X = randtree(h-1, rng, w, ratio); Y = randtree(rng.randrange(max(0, h-2), h), rng, w, ratio)
        if max(X.size, Y.size) <= ratio*min(X.size, Y.size): return Node(kids=(X, Y), w=w[h])

def write_cert(S, f):
    """blocks from the bottom up: B id junction length pinned-piece-end at-top; then E block end block end boundary"""
    at = {b: i for i, b in enumerate(S['order'])}; n = {b: i for i, b in enumerate(sorted(S['order']))}
    pin, linked = {}, {}
    for lv, x, y in S['edges']:
        for e in (x, y):
            linked.setdefault(e[0], set()).add(e[2])
            if e[1] != 'free': pin.setdefault(e[0], (e[2], int(e[1] == 'top')))
    for b in S['order']:
        if b in S['junction']: k, top = -1, 0
        elif b in pin: k, top = pin[b]
        else: k, top = next(i for i in (0, 1) if i not in linked.get(b, ())), 0     # pin the end with no edge
        print('B', n[b], int(b in S['junction']), '%.9f' % S['ln'][b], k, top, file=f)
    for lv, x, y in S['edges']: print('E', n[x[0]], x[2], n[y[0]], y[2], at[lv], file=f)

def main():
    if sys.argv[1] == 'cert':
        H, seed, w1 = int(sys.argv[2]), int(sys.argv[3]), Q(sys.argv[4])
        rng = random.Random(seed); w = [None] + [w1/8**k for k in range(H)]
        T = randtree(H, rng, w); memo = {}; best = None
        for k in range(1, 40):                      # of 39 root positions keep the solution with the widest margin
            for S in build(T, T.size*k/40, memo):
                m = check(S)[1]
                if best is None or m > best[0]: best = (m, S)
        with open(sys.argv[5], 'w') as f:
            print('# skeleton height %d seed %d w1 %s: %d blocks, smallest free-end margin %.2e' %
                  (H, seed, w1, len(best[1]['order']), best[0]), file=f)
            write_cert(best[1], f)
        print('height %d seed %d: %d blocks, length %.3f, smallest margin %.2e' %
              (H, seed, len(best[1]['order']), float(T.size), float(best[0])))
        return
    H, n, seed = map(int, sys.argv[1:4]); rng = random.Random(seed)
    w = [None] + [Q(1, 100000)/8**k for k in range(H)]
    ok = asked = blocks = 0; misses = []
    for _ in range(n):
        T = randtree(H, rng, w); memo = {}
        for k in range(20):
            z = T.size*Q(rng.randrange(1, 10000), 10000); Ss = build(T, z, memo); asked += 1
            if not Ss: misses.append(float(z/T.size)); continue
            total, _m = check(Ss[0])
            assert total == T.size and abs(rootpos(Ss[0]) - z) <= Q(1, 50)
            ok += 1; blocks = max(blocks, len(Ss[0]['order']))
    print('height %d, %d skeletons: %d of %d asked root positions built and checked; largest %d blocks; misses %s' %
          (H, n, ok, asked, blocks, [round(x, 4) for x in misses[:6]]))

if __name__ == '__main__': main()
