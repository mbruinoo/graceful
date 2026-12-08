# blockrule.py : block-zigzag labellings of 3-leg spiders with two legs differing by d (d = 1: dmove/spiderrule.py;
# d = 3: new, read off sched.cpp R1 builds), and their D-only chains replayed from the definition.
#
# d = 0 and d = 2: see lab0, lab2 below.
# d = 3, S(a, b, b+3), m = a+2b+3, centre K = b+1 (legs from the centre outwards):
#   A (a):    K+a, K+1, K+a-1, K+2, ...        inner block [K+1, K+a], lengths a, a-1, ..., 1
#   C (b+3):  K+a+1, then 0, m, 1, m-1, ...     lengths a+1, then K+a+1, m, m-1, ... (outer zigzag)
#   B (b):    K+a+2, K-1, K+a+3, K-2, ...       lengths a+2, ..., a+b+1 (middle zigzag)
# Chain, read backwards: delete the tips of B and C together (one D step) until B is gone, then delete both ends
# of the remaining path until 3 vertices remain.  Every intermediate placement must be graceful, every step a D move
# (two new leaves on old vertices, gap rule), start = edge 0-1 or path 0-2-1 (up to x -> m-x), end = the spider.
import sys
sys.path.insert(0, '../dmove')
from spiderrule import graceful, compress, is_D_step

def lab3(a, b):
    c = b + 3; m = a + b + c; K = b + 1
    A = [K + a - i // 2 if i % 2 == 0 else K + 1 + i // 2 for i in range(a)]
    C = [K + a + 1] + [i // 2 if i % 2 == 0 else m - i // 2 for i in range(c - 1)]
    B = [K + a + 2 + i // 2 if i % 2 == 0 else K - 1 - i // 2 for i in range(b)]
    return K, [A, B, C]

def lab2(a, b):
    """d = 2, S(a, b, b+2): A outer zigzag (top lengths, tip at 0 or m), B middle zigzag, C = one step then an
    inner zigzag (lengths c-1, then 1, 2, ..., c-2).  m = a+2b+2, K = m - floor(a/2), L0 = ceil(a/2) - 1."""
    c = b + 2; m = a + b + c; K = m - a // 2; L0 = (a + 1) // 2 - 1; H0 = K + 1
    A = [L0 - i // 2 if i % 2 == 0 else H0 + i // 2 for i in range(a)]
    B = [L0 + 2 + i // 2 if i % 2 == 0 else K - 1 - i // 2 for i in range(b)]
    C2 = L0 + c
    C = [L0 + 1, C2] + [C2 + (j + 1) // 2 if j % 2 == 1 else C2 - j // 2 for j in range(1, c - 1)]
    return K, [A, B, C]

def lab0(a, b):
    """d = 0, S(a, b, b): A outer zigzag as in lab2; C middle zigzag from L0+1; B = K-b, then an inner zigzag
    (lengths b, then 1, 2, ..., b-1).  m = a+2b, K = m - floor(a/2), L0 = ceil(a/2) - 1."""
    m = a + 2 * b; K = m - a // 2; L0 = (a + 1) // 2 - 1; H0 = K + 1
    A = [L0 - i // 2 if i % 2 == 0 else H0 + i // 2 for i in range(a)]
    C = [L0 + 1 + i // 2 if i % 2 == 0 else K - 1 - i // 2 for i in range(b)]
    B1 = K - b
    B = [B1] + [B1 - (j + 1) // 2 if j % 2 == 1 else B1 + j // 2 for j in range(1, b)]
    return K, [A, B, C]

def lab1(a, b):
    from spiderrule import labelling
    return labelling(a, b, b + 1)

def edges_of(K, legs):
    E = []
    for L in legs:
        prev = K
        for x in L: E.append((prev, x)); prev = x
    return E

def chain(K, legs, pairs):
    """peel tips of legs[pairs] together while legs[pairs[0]] nonempty; then peel path ends."""
    E = edges_of(K, legs); out = [E]; legs = [list(L) for L in legs]; cen = K
    i, j = pairs
    while legs[i]:
        gone = [legs[i][-1], legs[j][-1]]; legs[i].pop(); legs[j].pop()
        E, r = compress(E, gone); legs = [[r[x] for x in L] for L in legs]; cen = r[cen]; out.append(E)
    k = 3 - i - j
    path = legs[k][::-1] + [cen] + legs[j]
    while len(path) > 3:
        gone = [path[0], path[-1]]; path = path[1:-1]
        E, r = compress(E, gone); path = [r[x] for x in path]; out.append(E)
    return out[::-1]

def check(lab, a, b, d, pairs):
    K, legs = lab(a, b); m = a + 2 * b + d
    E = edges_of(K, legs)
    if not graceful(E, m): return 'formula not graceful'
    ch = chain(K, legs, pairs)
    seed = sorted(tuple(sorted(e)) for e in ch[0])
    if seed in ([(0, 1)], [(0, 2), (1, 2)]): pass
    elif seed == [(0, 1), (0, 2)]: ch = [[(len(E) - x, len(E) - y) for x, y in E] for E in ch]
    else: return f'bad seed {seed}'
    for k in range(1, len(ch)):
        if not graceful(ch[k], len(ch[k])): return f'step {k} not graceful'
        if not is_D_step(ch[k - 1], ch[k]): return f'step {k} not a D move'
    # the final tree is S(a, b, b+d)
    adj = {}
    for x, y in ch[-1]: adj.setdefault(x, []).append(y); adj.setdefault(y, []).append(x)
    cen = [v for v in adj if len(adj[v]) == 3]
    if len(cen) != 1: return 'not a spider' if not (a == 0 or b == 0) else 'OK path'
    L = []
    for w in adj[cen[0]]:
        k, prev, cur = 1, cen[0], w
        while len(adj[cur]) == 2: prev, cur = cur, [z for z in adj[cur] if z != prev][0]; k += 1
        L.append(k)
    if sorted(L) != sorted([a, b, b + d]): return f'wrong legs {L}'
    return f'OK steps={len(ch) - 1}'

RULES = {0: (lab0, (1, 2)), 3: (lab3, (1, 2)), 1: (lab1, (1, 2)), 2: (lab2, (1, 2))}
if __name__ == '__main__':
    d = int(sys.argv[1]); lab, pairs = RULES[d]
    for arg in sys.argv[2:]:
        if arg.startswith('grid'):
            G = int(arg[4:]); bad = []
            for a in range(1, G + 1):
                for b in range(1, G + 1):
                    r = check(lab, a, b, d, pairs)
                    if not r.startswith('OK'): bad.append((a, b, r))
            print(f'd={d} grid a, b <= {G}: {G*G} spiders, {len(bad)} failures', bad[:10])
        else:
            a, b = map(int, arg.split(','))
            print(f'd={d} S({a},{b},{b+d}) n={a+2*b+d+1}:', check(lab, a, b, d, pairs))
