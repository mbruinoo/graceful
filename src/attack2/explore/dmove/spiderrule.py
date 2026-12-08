# spiderrule.py : the "three blocks" recipe for 3-leg spiders S(a, b, c) with c = b+1 (and c = b+2, b even),
# replayed from the definition of move D.
#
# Labelling L(a, b, c), m = a+b+c, centre C = a+b+1 (legs listed from the centre outwards):
#   leg A (a vertices): C-a, C-1, C-a+1, C-2, ...   lengths a, a-1, ..., 1        (block [b+1, a+b])
#   leg B (b vertices): b,   C+1, b-1,  C+2, ...    lengths a+1, ..., a+b         (lows b.., highs C+1..)
#   leg Cc (c vertices): 0,  m,   1,    m-1, ...    lengths C, C+1, ..., m        (lows 0.., highs ..m)
# It is a permutation of 0..m iff floor(b/2)+1 = ceil(c/2).
# Recipe, read backwards: delete the tips of legs B and Cc (one D step) until b = 0; then the tree is the
# path Z(a+1) = 0, a+1, 1, a, ... (Rosa) and pathrule.py's zigzag peel (both ends) finishes.
# Forwards: path by the zigzag recipe from the seed, then grow legs B and Cc together, one vertex each per D step.
# For every (a, b, c) asked, the chain is built backwards by deleting vertices, then replayed FORWARDS:
# each step must be two new points (gaps g1 <= g2), old labels shifted by the gap rule, each new point a leaf on
# an old vertex, lengths exactly 1..m once each; start = edge 0-1 or path 0-2-1 (else the complement chain is
# used: D commutes with x -> m-x); end = the spider S(a, b, c) itself.
import sys

def labelling(a, b, c):
    m = a + b + c; C = a + b + 1
    A = [C - a + i // 2 if i % 2 == 0 else C - 1 - i // 2 for i in range(a)]
    B = [b - i // 2 if i % 2 == 0 else C + 1 + i // 2 for i in range(b)]
    Cc = [i // 2 if i % 2 == 0 else m - i // 2 for i in range(c)]
    return C, [A, B, Cc]

def edges_of(C, legs):
    E = []
    for L in legs:
        prev = C
        for x in L: E.append((prev, x)); prev = x
    return E

def graceful(E, m):
    labs = sorted(set(x for e in E for x in e))
    return labs == list(range(m + 1)) and sorted(abs(x - y) for x, y in E) == list(range(1, m + 1))

def compress(E, gone):
    keep = sorted(set(x for e in E for x in e) - set(gone)); r = {x: i for i, x in enumerate(keep)}
    return [(r[x], r[y]) for x, y in E if x not in gone and y not in gone], r

def chain(a, b, c):
    """returns list of edge lists (labelled trees), from the final spider down to the seed"""
    C, legs = labelling(a, b, c); m = a + b + c
    E = edges_of(C, legs); out = [E]
    # vertices are identified by label; keep track of leg tips via relabel maps
    legs = [list(L) for L in legs]; cen = C
    def peel(tipsets):
        nonlocal E, legs, cen
        gone = [L[-1] for L in tipsets]
        for L in tipsets: L.pop()
        E, r = compress(E, gone)
        legs = [[r[x] for x in L] for L in legs]; cen = r[cen]
        out.append(E)
    while len(legs[1]) > 0:
        peel([legs[1], legs[2]])
    # now a path: leg A reversed, centre, leg Cc (one vertex if c = b+1; two if c = b+2)
    path = legs[0][::-1] + [cen] + legs[2]
    while len(path) > 3:
        gone = [path[0], path[-1]]; path = path[1:-1]
        E, r = compress(E, gone); path = [r[x] for x in path]; out.append(E)
    return out[::-1]

def is_D_step(E0, E1):
    """E1 arises from E0 by move D?  The new points must be two leaves X < Y of E1; then g1 = X, g2 = Y-1."""
    m0 = len(E0); m1 = len(E1)
    if m1 != m0 + 2: return False
    deg1 = {}
    for x, y in E1: deg1[x] = deg1.get(x, 0) + 1; deg1[y] = deg1.get(y, 0) + 1
    leaves = sorted(v for v in deg1 if deg1[v] == 1)
    S1 = set(map(frozenset, E1))
    for i in range(len(leaves)):
        for j in range(i + 1, len(leaves)):
            X, Y = leaves[i], leaves[j]; g1, g2 = X, Y - 1
            sh = lambda z: z + (z >= g1) + (z >= g2)
            old = set(frozenset((sh(x), sh(y))) for x, y in E0)
            if len(old) != m0 or not old <= S1: continue
            new = S1 - old
            if len(new) == 2 and all(len(e & {X, Y}) == 1 for e in new): return (g1, g2)
    return False

def check(a, b, c, verbose=False):
    m = a + b + c; C, legs = labelling(a, b, c)
    if not graceful(edges_of(C, legs), m): return 'formula not graceful'
    ch = chain(a, b, c)
    comp = False
    seed = sorted(tuple(sorted(e)) for e in ch[0])
    if seed in ([(0, 1)], [(0, 2), (1, 2)]): pass
    elif seed == [(0, 1), (0, 2)]: comp = True
    else: return f'bad seed {seed}'
    if comp: ch = [[(len(E) - x, len(E) - y) for x, y in E] for E in ch]
    gaps = []
    for k in range(1, len(ch)):
        if not graceful(ch[k], len(ch[k])): return f'step {k} not graceful'
        g = is_D_step(ch[k - 1], ch[k])
        if not g: return f'step {k} not a D move'
        gaps.append(g)
    # final tree is S(a,b,c): degree sequence + leg lengths
    E = ch[-1]; adj = {}
    for x, y in E: adj.setdefault(x, []).append(y); adj.setdefault(y, []).append(x)
    cen = [v for v in adj if len(adj[v]) == 3]
    if len(cen) != 1: return 'not a spider'
    L = []
    for w in adj[cen[0]]:
        k, prev, cur = 1, cen[0], w
        while len(adj[cur]) == 2: prev, cur = cur, [z for z in adj[cur] if z != prev][0]; k += 1
        L.append(k)
    if sorted(L) != sorted([a, b, c]): return f'wrong legs {L}'
    if verbose: print('   gaps:', gaps)
    return f'OK steps={len(gaps)} complement={comp}'

if __name__ == '__main__':
    for arg in [x for x in sys.argv[1:] if x != '-v']:
        if arg == 'grid':
            for dc in (0, 1, 2):
                bad = 0; tot = 0
                for a in range(1, 41):
                    for b in range(1, 41):
                        c = b + dc
                        if (b // 2) + 1 != (c + 1) // 2: continue
                        r = check(a, b, c); tot += 1
                        if not r.startswith('OK'): bad += 1
                print(f'grid a, b <= 40, c = b+{dc}: {tot} spiders, {bad} failures')
            continue
        a, b, c = map(int, arg.split(','))
        print(f'S({a},{b},{c}) n={a+b+c+1}:', check(a, b, c, verbose=('-v' in sys.argv)))
