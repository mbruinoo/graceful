# check.py : checks every formula used in PROOF.txt, independently of ../dmove/spiderrule.py.
#
#   python3 check.py spider AMAX BMAX      Lemmas 1-4 and the full chain for S(a,b,b+1), 1 <= a <= AMAX, 1 <= b <= BMAX
#   python3 check.py big a,b [a,b ...]     the same for single large spiders
#   python3 check.py path MMAX             Lemma 5 (zigzag peel) for 3 <= m <= MMAX
#   python3 check.py layer N COUNT SEED BMAX   Lemma 2/3 for COUNT random graceful trees T on <= N vertices
#                                              (v = the vertex with the top label), every 1 <= b <= BMAX
#
# Conventions (as in PROOF.txt).  A labelled tree is a list of edges between labels.  Legs are listed from the
# centre outwards.  D move, from the definition (../legmove/PROOF_IC2.txt): gaps g1 <= g2, old label z goes to
# z + [z >= g1] + [z >= g2], new points X = g1, Y = g2 + 1, each new point a leaf on an OLD vertex, and the new
# placement has lengths exactly 1..m+2.
import sys, random

def ceil2(x): return (x + 1) // 2

def outer_legs(t, b):
    """legs B (b vertices) and Cc (b+1 vertices) of T_b, and the centre label C = t+b+1, m = t+2b+1"""
    C = t + b + 1; m = t + 2 * b + 1
    B = [b - i // 2 if i % 2 == 0 else C + 1 + i // 2 for i in range(b)]
    Cc = [i // 2 if i % 2 == 0 else m - i // 2 for i in range(b + 1)]
    return C, m, B, Cc

def layer(TE, t, b):
    """T_b: T (edges on labels 0..t, v = t) shifted up by b+1, plus legs B, Cc at v"""
    C, m, B, Cc = outer_legs(t, b)
    E = [(x + b + 1, y + b + 1) for x, y in TE]
    for L in (B, Cc):
        p = C
        for x in L: E.append((p, x)); p = x
    return E, C, m, B, Cc

def compZ(a):  # the leg-A path of PROOF.txt, labels 0..a, v = a at the start: a, 0, a-1, 1, ...
    return [a - i // 2 if i % 2 == 0 else (i - 1) // 2 for i in range(a + 1)]

def path_edges(seq): return [(seq[i], seq[i + 1]) for i in range(len(seq) - 1)]

def graceful(E):
    m = len(E)
    return sorted({x for e in E for x in e}) == list(range(m + 1)) and sorted(abs(x - y) for x, y in E) == list(range(1, m + 1))

def compact(E, gone):
    keep = sorted({x for e in E for x in e} - set(gone)); r = {x: i for i, x in enumerate(keep)}
    return [(r[x], r[y]) for x, y in E if x not in gone and y not in gone], r

def canon(E): return sorted(tuple(sorted(e)) for e in E)

def D_forward_ok(E0, E1, X, Y):
    """E1 arises from E0 by move D with new points X < Y (g1 = X, g2 = Y-1), from the definition"""
    m = len(E0)
    if len(E1) != m + 2 or not X < Y or not graceful(E0) or not graceful(E1): return False
    g1, g2 = X, Y - 1
    s = lambda z: z + (z >= g1) + (z >= g2)
    old = {frozenset((s(x), s(y))) for x, y in E0}
    new = {frozenset(e) for e in E1} - old
    if len(old) != m or not old <= {frozenset(e) for e in E1} or len(new) != 2: return False
    olds = {s(z) for z in range(m + 1)}
    for e in new:                          # each new edge: one new point, one old vertex
        if len(e & {X, Y}) != 1 or len(e & olds) != 1: return False
    return {x for e in new for x in e if x in (X, Y)} == {X, Y}

def legs_of(E, centre=None):
    """sorted leg lengths of a spider; for a path pass the centre label to read its two legs"""
    adj = {}
    for x, y in E: adj.setdefault(x, []).append(y); adj.setdefault(y, []).append(x)
    cen = [v for v in adj if len(adj[v]) >= 3] if centre is None else [centre]
    if len(cen) != 1: return None
    L = []
    for w in adj[cen[0]]:
        k, p, c = 1, cen[0], w
        while len(adj[c]) == 2: p, c = c, [z for z in adj[c] if z != p][0]; k += 1
        if len(adj[c]) != 1: return None
        L.append(k)
    return sorted(L)

def spider_case(a, b, full=True):
    """returns '' if all is well, else a message"""
    TE = path_edges(compZ(a))
    E, C, m, B, Cc = layer(TE, a, b)
    # Lemma 1: graceful, blocks
    if not graceful(E): return 'L not graceful'
    if C != a + b + 1 or m != a + 2 * b + 1: return 'C/m'
    lows = sorted([x for x in B + Cc if x <= b]); highs = sorted([x for x in B + Cc if x > C])
    if lows != list(range(b + 1)) or highs != list(range(C + 1, m + 1)): return 'blocks'
    lenT = sorted(abs(x - y) for x, y in E[:a]); lenO = sorted(abs(x - y) for x, y in E[a:])
    if lenT != list(range(1, a + 1)) or lenO != list(range(a + 1, m + 1)): return 'length split'
    if legs_of(E, None if a else C) != sorted(([a] if a else []) + [b, b + 1]): return 'not S(a,b,b+1)'
    # Lemma 4 (tips, neighbours, new lengths)
    X, Y = B[-1], Cc[-1]
    if X > Y: X, Y = Y, X
    if (X, Y) != (ceil2(b), C + ceil2(b)): return f'tips {X},{Y}'
    nbr = {B[-1]: (B[-2] if b >= 2 else C), Cc[-1]: Cc[-2]}
    want = {X: Y + 1, Y: X + 1} if b % 2 == 0 else {X: Y - 1, Y: X - 1}
    if nbr != want: return f'neighbours {nbr} want {want}'
    if sorted(abs(k - v) for k, v in nbr.items()) != [C - 1, C + 1]: return 'new lengths'
    # Lemma 3: delete tips, compact -> exactly T_{b-1} (same legs, same order), no mirror
    E1, r = compact(E, [X, Y])
    E2, C2, m2, B2, Cc2 = layer(TE, a, b - 1)
    if canon(E1) != canon(E2): return 'peel != L(a,b-1,b)'
    if [r[x] for x in B[:-1]] != B2 or [r[x] for x in Cc[:-1]] != Cc2 or r[C] != C2: return 'leg order'
    # the step is a D move from the definition
    if not D_forward_ok(E2, E, X, Y): return 'not a D move'
    return ''

def Z(m): return [j // 2 if j % 2 == 0 else m - j // 2 for j in range(m + 1)]

def path_case(m):
    z = Z(m)
    if not graceful(path_edges(z)): return 'Z not graceful'
    inner = z[1:-1]; r = {x: i for i, x in enumerate(sorted(inner))}
    peeled = [r[x] for x in inner]
    if peeled != [(m - 2) - x for x in Z(m - 2)]: return 'peel != comp Z(m-2)'
    E1 = path_edges(z); E0 = path_edges(peeled)
    X, Y = sorted((z[0], z[-1]))
    if not D_forward_ok(E0, E1, X, Y): return 'not D'
    # complement of a D move is a D move (Lemma 6), checked on this instance
    cz = [m - x for x in z]; cp = [(m - 2) - x for x in peeled]
    if not D_forward_ok(path_edges(cp), path_edges(cz), *sorted((cz[0], cz[-1]))): return 'comp not D'
    return ''

def full_chain(a, b):
    """the whole chain, replayed forwards; returns (ok, used_complement)"""
    TE = path_edges(compZ(a))
    chain = [layer(TE, a, k)[0] for k in range(b, -1, -1)]          # T_b ... T_0
    # T_0 = Z(a+1) as a path: check
    T0 = layer(TE, a, 0)[0]
    if canon(T0) != canon(path_edges(Z(a + 1))): return (False, 'T0 != Z(a+1)')
    seq = Z(a + 1); M = a + 1
    while len(seq) > 3:
        inner = seq[1:-1]; r = {x: i for i, x in enumerate(sorted(inner))}; seq = [r[x] for x in inner]
        chain.append(path_edges(seq))
    chain = chain[::-1]
    seed = canon(chain[0]); comp = False
    if seed in ([(0, 1)], [(0, 2), (1, 2)]): pass
    elif seed == [(0, 1), (0, 2)]:
        comp = True; chain = [[(len(E) - x, len(E) - y) for x, y in E] for E in chain]
    else: return (False, 'seed')
    for k in range(1, len(chain)):
        E0, E1 = chain[k - 1], chain[k]
        lab0 = {x for e in E0 for x in e}
        # find the two new points: the leaves X<Y with E1 - {X,Y} compacting to E0
        deg = {}
        for x, y in E1: deg[x] = deg.get(x, 0) + 1; deg[y] = deg.get(y, 0) + 1
        ok = False
        lv = sorted(v for v in deg if deg[v] == 1)
        for i in range(len(lv)):
            for j in range(i + 1, len(lv)):
                if canon(compact(E1, [lv[i], lv[j]])[0]) == canon(E0) and D_forward_ok(E0, E1, lv[i], lv[j]): ok = True
        if not ok: return (False, f'step {k}')
    if legs_of(chain[-1], None if a else a + b + 1) != sorted(([a] if a else []) + [b, b + 1]): return (False, 'final shape')
    if len(chain) - 1 != b + a // 2: return (False, 'step count')
    if comp != (a % 4 == 3): return (False, f'complement rule a={a}')
    return (True, comp)

def random_graceful_tree(n, rng):
    """random tree on n vertices with a graceful labelling, by random backtracking on lengths m..1"""
    m = n - 1
    for _ in range(200):
        lab = {0, m}; E = [(0, m)]
        def rec(d):
            if d == 0: return True
            opts = [(x, x + d) for x in range(0, m - d + 1) if (x in lab) != (x + d in lab)]
            rng.shuffle(opts)
            for x, y in opts[:3]:
                new = y if x in lab else x
                lab.add(new); E.append((x, y))
                if rec(d - 1): return True
                lab.discard(new); E.pop()
            return False
        if rec(m - 1): return E
    return None

def layer_case(TE, b):
    t = len(TE)
    E, C, m, B, Cc = layer(TE, t, b)
    if not graceful(E): return 'T_b not graceful'
    X, Y = sorted((B[-1], Cc[-1]))
    if (X, Y) != (ceil2(b), C + ceil2(b)): return 'tips'
    E1, r = compact(E, [X, Y]); E2 = layer(TE, t, b - 1)[0]
    if canon(E1) != canon(E2): return 'peel'
    if not D_forward_ok(E2, E, X, Y): return 'not D'
    return ''

def formula3(a, b, c):
    """the three-block formula for any c (graceful iff floor(b/2)+1 = ceil(c/2)); legs A, B, Cc and C"""
    m = a + b + c; C = a + b + 1
    A = [C - a + i // 2 if i % 2 == 0 else C - 1 - i // 2 for i in range(a)]
    Bl = [b - i // 2 if i % 2 == 0 else C + 1 + i // 2 for i in range(b)]
    Cc = [i // 2 if i % 2 == 0 else m - i // 2 for i in range(c)]
    E = []
    for L in (A, Bl, Cc):
        p = C
        for x in L: E.append((p, x)); p = x
    return E, C, A, Bl, Cc

def extra_case(a, b, dc):
    """Lemma 7: dc = 0 (b odd): delete tips of A, B -> L(a-1, b-1, b); dc = 2 (b even): tips of A, Cc -> L(a-1, b, b+1)"""
    E, C, A, Bl, Cc = formula3(a, b, b + dc)
    if not graceful(E): return 'not graceful'
    if legs_of(E) != sorted([a, b, b + dc]): return 'shape'
    tA = A[-1]
    if tA != C - ceil2(a): return 'A tip'
    other = Bl[-1] if dc == 0 else Cc[-1]
    X, Y = sorted((tA, other))
    E1, r = compact(E, [X, Y])
    tgt = formula3(a - 1, b - 1, b) if dc == 0 else formula3(a - 1, b, b + 1)
    if canon(E1) != canon(tgt[0]): return 'peel'
    if not D_forward_ok(tgt[0], E, X, Y): return 'not D'
    return ''

def four1_case(x, b):
    """S(1, x, b, b+1): T = Z(x+1) with v = its top label x+1 (position 1).  T_0 minus its leaves 0, 1 = comp Z(x)"""
    t = x + 1; TE = path_edges(Z(t))
    E, C, m, B, Cc = layer(TE, t, b)
    if not graceful(E) or legs_of(E) != sorted([1, x, b, b + 1]): return 'T_b'
    T0 = layer(TE, t, 0)[0]
    E1, _ = compact(T0, [0, 1])
    if canon(E1) != canon(path_edges([x - v for v in Z(x)])): return 'T_0 peel'
    if not D_forward_ok(E1, T0, 0, 1): return 'T_0 step not D'
    return ''

def star_case(s):
    """T = star, centre s on top, leaves 0..s-1.  T_0 minus leaves 0, 1 = the star with s-1 leaves, centre on top"""
    T0 = layer([(s, i) for i in range(s)], s, 0)[0]
    E1, _ = compact(T0, [0, 1])
    want = layer([(s - 2, i) for i in range(s - 2)], s - 2, 0)[0] if s >= 2 else None
    if s >= 2 and (canon(E1) != canon(want) or not D_forward_ok(E1, T0, 0, 1)): return 'star'
    return ''

if __name__ == '__main__':
    mode = sys.argv[1]
    if mode == 'spider':
        A, Bm = int(sys.argv[2]), int(sys.argv[3]); bad = 0; tot = 0; comps = 0
        for a in range(1, A + 1):
            for b in range(1, Bm + 1):
                tot += 1
                for k in range(1, b + 1):
                    msg = spider_case(a, k)
                    if msg: print('FAIL', a, k, msg); bad += 1; break
                ok, c = full_chain(a, b)
                if not ok: print('FAIL chain', a, b, c); bad += 1
                comps += (c is True)
        print(f'spider: a <= {A}, b <= {Bm}: {tot} spiders, {bad} failures, {comps} chains via complement')
    elif mode == 'big':
        for arg in sys.argv[2:]:
            a, b = map(int, arg.split(','))
            msgs = [spider_case(a, k) for k in range(1, b + 1)]
            ok, c = full_chain(a, b)
            print(f'S({a},{b},{b+1}) n={a+2*b+2}: lemmas', 'OK' if not any(msgs) else [m for m in msgs if m][:1],
                  '| chain', 'OK' if ok else c, '| complement' if c is True else '')
    elif mode == 'path':
        M = int(sys.argv[2]); bad = [m for m in range(3, M + 1) if path_case(m)]
        print(f'path: 3 <= m <= {M}: failures {bad}')
    elif mode == 'extra':
        A, Bm = int(sys.argv[2]), int(sys.argv[3]); bad = 0; tot = 0
        for a in range(1, A + 1):
            for b in range(1, Bm + 1):
                dc = 0 if b % 2 else 2; tot += 1
                msg = extra_case(a, b, dc)
                if msg: print('FAIL', a, b, dc, msg); bad += 1
        print(f'extra (Lemma 7): a <= {A}, b <= {Bm}: {tot} cases (c = b for b odd, c = b+2 for b even), {bad} failures')
    elif mode == 'four1':
        X, Bm = int(sys.argv[2]), int(sys.argv[3]); bad = 0
        for x in range(1, X + 1):
            for b in range(1, Bm + 1):
                msg = four1_case(x, b)
                if msg: print('FAIL', x, b, msg); bad += 1
        print(f'four1 (S(1,x,b,b+1)): x <= {X}, b <= {Bm}: {bad} failures')
    elif mode == 'star':
        S = int(sys.argv[2]); bad = [s for s in range(1, S + 1) if star_case(s)]
        print(f'star: s <= {S}: failures {bad}')
    elif mode == 'layer':
        N, COUNT, SEED, Bm = map(int, sys.argv[2:6]); rng = random.Random(SEED); bad = 0; done = 0
        for _ in range(COUNT):
            n = rng.randint(2, N); TE = random_graceful_tree(n, rng)
            if TE is None: continue
            done += 1
            for b in range(1, Bm + 1):
                msg = layer_case(TE, b)
                if msg: print('FAIL', TE, b, msg); bad += 1; break
        print(f'layer: {done} random graceful trees on 2..{N} vertices, b <= {Bm}: {bad} failures')
