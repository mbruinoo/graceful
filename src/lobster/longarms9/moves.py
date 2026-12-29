# moves.py: LONG_ARMS_9.md section on extra moves.  As ride.py, plus: the other child's line may go into ANY gap of the
# parent child's line, the parent stretch may sit on either side of u, and the cut edges are re-matched to boundaries
# (bipartite matching).  Compares, for long parent stretches, the share of root positions built.  usage: python3 moves.py
import sys, random, time
from fractions import Fraction as Q
sys.path.insert(0, '../longarms6')
import ride
from relax import skeleton

def match(Z):
    """assign every cut edge its own boundary; True and Z['edges'] rewritten if possible"""
    lo, _ = ride.lows(Z); L = Z['ln']; order = Z['order']; at = {b: i for i, b in enumerate(order)}
    pt = lambda e: lo[e[0]] + (L[e[0]] if e[1] == 'top' else 0)
    def fits(x, y, k):
        if at[x[0]] > at[y[0]]: x, y = y, x
        if not at[x[0]] <= k < at[y[0]]: return False
        m = lo[order[k]] + L[order[k]]
        if 'free' not in (x[1], y[1]): return pt(x) == m == pt(y)
        f, g = (x, y) if x[1] == 'free' else (y, x)
        p = 2*m - pt(g); return lo[f[0]] < p < lo[f[0]] + L[f[0]]
    n = len(order) - 1
    cand = [[k for k in range(n) if fits(x, y, k)] for _, x, y in Z['edges']]
    if any(not c for c in cand): return False
    owner = [None]*n
    def aug(e, seen):
        for k in cand[e]:
            if k in seen: continue
            seen.add(k)
            if owner[k] is None or aug(owner[k], seen): owner[k] = e; return True
        return False
    if not all(aug(e, set()) for e in sorted(range(n), key=lambda e: len(cand[e]))): return False
    for k, e in enumerate(owner): Z['edges'][e] = [order[k], Z['edges'][e][1], Z['edges'][e][2]]
    return True

def joins(P, F, w):
    u_ = None
    Z0 = {'ln': {**P['ln'], **F['ln']}, 'junction': set(P['junction'] | F['junction'])}
    A = P['root']; u = ride.new(Z0, 0, True); R = ride.new(Z0, w); i = P['order'].index(A)
    base = P['order'][:i+1] + [u, R] + P['order'][i+1:]
    edges = [list(e) for e in P['edges']] + [list(e) for e in F['edges']]
    edges += [[None, (A, 'top', 1), (u, 'bot', 0)], [None, (u, 'bot', 0), (R, 'bot', 0)], [None, (u, 'bot', 0), (F['root'], 'free', 1)]]
    for j in range(len(base)+1):
        if j == i+1: continue                      # not between A and u
        order = base[:j] + F['order'] + base[j:]
        if order.index(u) + 1 != order.index(R): continue
        yield {'order': order, 'ln': Z0['ln'], 'junction': Z0['junction'], 'edges': [list(e) for e in edges], 'root': R}

def joins2(P, F, w):
    """the parent stretch cut in two: R1 (next to u, a share of w) goes into the gap above A, R2 (holds the root end,
    on its top) may go into any gap"""
    for share in (Q(1, 20), Q(1, 4), Q(1, 2), Q(3, 4)):
        Z0 = {'ln': {**P['ln'], **F['ln']}, 'junction': set(P['junction'] | F['junction'])}
        A = P['root']; u = ride.new(Z0, 0, True); R1 = ride.new(Z0, w*share); R2 = ride.new(Z0, w*(1-share)); i = P['order'].index(A)
        base = P['order'][:i+1] + [u, R1] + P['order'][i+1:]
        for above in (True, False):
            line = base + F['order'] if above else F['order'] + base
            for j in range(len(line)+1):
                order = line[:j] + [R2] + line[j:]
                if order.index(u) != order.index(A) + 1 or order.index(R1) != order.index(u) + 1:
                    if order.index(R1) != order.index(u) + 1 or order.index(u) != order.index(A) + 1: continue
                for link in (((R1, 'free', 1), (R2, 'bot', 0)), ((R1, 'top', 1), (R2, 'free', 0))):
                    edges = [list(e) for e in P['edges']] + [list(e) for e in F['edges']]
                    edges += [[None, (A, 'top', 1), (u, 'bot', 0)], [None, (u, 'bot', 0), (R1, 'bot', 0)],
                              [None, (u, 'bot', 0), (F['root'], 'free', 1)], [None, link[0], link[1]]]
                    yield {'order': order, 'ln': Z0['ln'], 'junction': Z0['junction'], 'edges': edges, 'root': R2}

def build(N, z, memo, keep=3):
    key = (id(N), z)
    if key in memo: return memo[key]
    memo[key] = []; out = []
    if N.kids is None:
        S = ride.stretch(N.size, z); out = [S] if S else []
    else:
        X, Y = N.kids
        # where could the parent child's root be?  z - w, or that minus the whole length of the other child
        for P, F in ((X, Y), (Y, X)):
            for t in (z - N.w, z - N.w - F.size, z, z - F.size, z - N.w/4, z - N.w/2, P.size, P.size/2 + z/8):
                if len(out) >= keep or not 0 <= t <= P.size: continue
                for TP in build(P, t, memo):
                    ta = ride.rootpos(TP); frees = []
                    if F.kids is None: frees = [ride.whole(F.size)]
                    else:
                        for q in (P.size - ta + N.w, F.size - ta):
                            for off in (Q(1, 2), Q(1, 10), Q(9, 10)):
                                zz = q + off*F.w
                                if 0 <= zz <= F.size: frees += build(F, zz, memo)[:1]
                    for TF in frees[:4]:
                        import itertools
                        for Z in itertools.chain(joins(ride.copy(TP), ride.copy(TF), N.w), joins2(ride.copy(TP), ride.copy(TF), N.w)):
                            if abs(ride.rootpos(Z) - z) > Q(1, 20): continue
                            if not match(Z): continue
                            ride.check(Z); out.append(Z); break
                        if len(out) >= keep: break
                    if len(out) >= keep: break
    memo[key] = out; return out

if __name__ == '__main__':
    for h in (1, 2, 3):
        for r in (Q(3, 10), Q(1)):
            res = []
            for f in (ride.build, build):
                rng = random.Random(7); ok = n = 0; t0 = time.time()
                for _ in range(20):
                    T = skeleton(h, rng, r/8**(h-1), 1.2, True, 8); memo = {}
                    for k in range(20):
                        z = T.size*Q(rng.randrange(1, 10000), 10000); ok += bool(f(T, z, memo)); n += 1
                    if time.time()-t0 > 60: break
                res.append((ok/n, n))
            print('height %d, lowest parent stretch %g: the one rule %.3f, with the extra moves %.3f (%d positions)'
                  % (h, float(r), res[0][0], res[1][0], res[1][1]), flush=True)
