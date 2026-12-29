# places.py: LONG_ARMS_8.md. The integer bookkeeping of the lemma on trees of the theorem's own size (hundreds of
# millions of nodes; no piece is labelled).  Take a skeleton, stretch lengths in nodes meeting the theorem's conditions,
# the rough labelling built by ../longarms6/ride.py, cut at rounded places, give every piece a colour split with
# imbalance up to 2e, and solve every cut edge for its end places.  Checks: joined junction edges come out exact, and
# every free end lands 5 or more places inside its colour.   usage: python3 places.py H trees seed imbalance_factor
import sys, random
from fractions import Fraction as Q
sys.path.insert(0, '../longarms6')
import ride

def skeleton(h, rng, w, l):
    if h == 0: return ride.Node(size=Q(rng.randrange(l, 3*l)))
    while True:
        X = skeleton(h-1, rng, w, l); Y = skeleton(rng.randrange(max(0, h-2), h), rng, w, l)
        if max(X.size, Y.size) <= Q(29, 10)*min(X.size, Y.size): return ride.Node(kids=(X, Y), w=Q(w[h]))

def rough(T, rng, mu):
    memo = {}
    for _ in range(200):
        for S in ride.build(T, Q(rng.randrange(1, int(T.size))), memo):
            if ride.check(S)[1] >= mu: return S
    raise RuntimeError('no rough labelling with the margin')

def places(S, rng, e, factor):
    """returns (edges checked, failures)"""
    lo, _ = ride.lows(S); order = S['order']; J = S['junction']
    # node counts: a junction is 1; a cut stretch is split at its rough point, moved by up to 2
    n = {}
    pairs = {}                                              # the two pieces of a cut end stretch
    for lv, x, y in S['edges']:
        if x[0] not in J and y[0] not in J: pairs[x[0]] = y[0]
    other = {b: a for a, b in pairs.items()}
    for b in order:
        if b in J: n[b] = 1
        elif b in n: continue
        elif b in pairs or b in other:
            a, c = (b, pairs[b]) if b in pairs else (other[b], b)
            total = int(S['ln'][a] + S['ln'][c]); n[a] = int(S['ln'][a]) + rng.randrange(-1, 3); n[c] = total - n[a]
        else: n[b] = int(S['ln'][b])
    # colours of the end nodes: walk the tree of blocks
    inc = {b: [] for b in order}
    for k, (lv, x, y) in enumerate(S['edges']): inc[x[0]].append((k, 0)); inc[y[0]].append((k, 1))
    col = {}; todo = [order[0]]; entry = {order[0]: None}
    seen = {order[0]}
    while todo:
        b = todo.pop()
        base = col.setdefault((b, 'own'), 0)
        for k, side in inc[b]:
            me = S['edges'][k][1+side]; you = S['edges'][k][2-side]
            if (k, side) not in col:                        # an end of b not yet coloured
                col[(k, side)] = base if b in J else base ^ rng.randrange(2)
            col[(k, 1-side)] = col[(k, side)] ^ 1
            if you[0] not in seen:
                seen.add(you[0]); col[(you[0], 'own')] = col[(k, 1-side)]; todo.append(you[0])
    assert len(seen) == len(order)
    size = {}
    for b in order:
        if b in J: size[b] = [0, 0]; size[b][col[(b, 'own')]] = 1
        else:
            d = min(int(2*e*factor), n[b] - 60); d -= (n[b] - d) % 2          # |colour 0 - colour 1| = d
            sign = 1 if factor > 1 else rng.choice((1, -1))
            size[b] = [(n[b] + sign*d)//2, (n[b] - sign*d)//2]
    below = {}; c = [0, 0]; M = {}; total = 0
    for b in order:
        below[b] = list(c); c = [c[0]+size[b][0], c[1]+size[b][1]]; total += n[b]; M[b] = total
    bad = 0
    for k, (lv, x, y) in enumerate(S['edges']):
        ends = [(x, col[(k, 0)]), (y, col[(k, 1)])]
        want = M[lv] - 1 - below[x[0]][ends[0][1]] - below[y[0]][ends[1][1]]     # p + q
        def fixed(end, c, depth):
            b = end[0]
            if b in J: return 0
            return depth if end[1] == 'bot' else size[b][c] - 1 - depth
        if x[1] != 'free' and y[1] != 'free':
            assert x[0] in J or y[0] in J, 'a pinned-pinned edge without a junction'
            if x[0] not in J: (j, cj), (p, cp) = ends[1], ends[0]
            else: (j, cj), (p, cp) = ends[0], ends[1]
            if want != fixed(p, cp, 0): bad += 1
        else:
            (f, cf), (g, cg) = (ends[0], ends[1]) if x[1] == 'free' else (ends[1], ends[0])
            q = want - fixed(g, cg, 1)
            if not 5 <= q <= size[f[0]][cf] - 6: bad += 1
    return len(S['edges']), bad

if __name__ == '__main__':
    H, trees, seed, factor = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), float(sys.argv[4])
    rng = random.Random(seed); e = 5
    wmin = 2**H*(320*e + 1200)
    w = [None] + [wmin*8**(H-k) for k in range(1, H+1)]; l = 100*8**H*w[1]
    edges = bad = 0; biggest = 0
    for _ in range(trees):
        T = skeleton(H, rng, w, l); S = rough(T, rng, Q(wmin, 20))
        for _ in range(20):
            a, b = places(S, rng, e, factor); edges += a; bad += b
        biggest = max(biggest, int(T.size))
    print('height %d, %d skeletons x 20 colourings, imbalance %g x bound: %d cut edges solved, %d out of range; largest tree %d nodes'
          % (H, trees, factor, edges, bad, biggest))
