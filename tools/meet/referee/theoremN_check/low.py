# Referee A: starts A and B of Theorem N section 3, built from the page, and W(t)
# computed from its definition (full lists, minus fixed places, plus fixed sums).
import math

def squares(f):
    """a=1 squares: edges (place on X, place on Y), f rounds"""
    E = []
    for r in range(f):
        blk1 = [r*r - r + i for i in range(2*r)] + [r*r + r]      # 2r ends and next place of X
        blk2 = [r*r + r + 1 + i for i in range(2*r+1)]
        ys = [r*r + i for i in range(2*r+1)]
        for b in (blk1, blk2):
            E += [(b[i], ys[(i+r) % (2*r+1)]) for i in range(2*r+1)]
    assert sorted(a+b for a, b in E) == list(range(2*f*f))
    return E

def path_of(E, start):
    nb = {}
    for x, y in E:
        nb.setdefault(('X', x), []).append(('Y', y)); nb.setdefault(('Y', y), []).append(('X', x))
    arms = []
    for first in nb[start]:
        prev, cur, arm = start, first, [first]
        while len(nb[cur]) == 2:
            nxt = [w for w in nb[cur] if w != prev][0]
            prev, cur = cur, nxt; arm.append(cur)
        arms.append(arm)
    return arms

def other(s): return 'Y' if s == 'X' else 'X'

def climb(end, target, step, shift):
    side, pl = end; out = []
    while pl < target:
        pl = min(target, pl+step) if target-pl > step else target
        side = other(side); out.append((side, pl - (shift if pl < target else shift)))
    return out

def start_A(d, f):
    zig = [('X' if t % 2 == 0 else 'Y', t//2) for t in range(d+1)]
    xs = zig[-1][0]; p = d//2
    if xs == 'Y':                     # rename so that x is an X-place
        zig = [(other(s), i) for s, i in zig]
    px = p if d % 2 == 0 else p+1     # shift of the Y places
    sq = squares(f)
    E = [(zig[t], zig[t+1]) for t in range(d)]
    # the squares on the free places: X shifted by p, Y by px
    shifted = [(('X', a+p), ('Y', b+px)) for a, b in sq]
    arms = path_of(sq, ('X', 0))
    arms = [[(s, i+(p if s == 'X' else px)) for s, i in arm] for arm in arms]
    x = ('X', p)
    onpath = set([x] + arms[0] + arms[1])
    zsums = sorted(a[1]+b[1] for a, b in E)
    assert zsums == list(range(d))
    sqs = sorted(a[1]+b[1] for a, b in shifted)
    assert sqs == list(range(d, d+2*f*f)), (d, f, sqs[:3])
    used = set(zig) | set(v for e in shifted for v in e)
    P0 = 10*f*f
    base = list(E) + [(a, b) for a, b in shifted if a in onpath and b in onpath]
    for sh0, sh1 in ((i, j) for i in range(0, 40) for j in range(0, 40) if i != j):
        climbs = [climb(arms[0][-1], P0, max(3*f, f*f//40), sh0), climb(arms[1][-1], P0, max(3*f, f*f//40)+1, sh1)]
        pres_places = set(zig) | onpath; pres_edges = list(base); clash = False
        for arm, c in zip(arms, climbs):
            chain = [arm[-1]] + c
            clash = clash or bool(set(c) & pres_places)
            pres_edges += list(zip(chain, chain[1:])); pres_places |= set(c)
        sums = [a[1]+b[1] for a, b in pres_edges]
        if not clash and len(sums) == len(set(sums)) and d+2*f*f-1 < min(c[0][1]+arm[-1][1] for c, arm in zip(climbs, arms)):
            break
    else:
        raise AssertionError('climb sums clash')
    free_paths = f-1
    return dict(places=pres_places, edges=pres_edges, P0=P0, f=f, top=p+f*f, free=free_paths, ends=[arms[0][-1], arms[1][-1]])

def start_B(z, f):
    zig = [('X' if t % 2 == 0 else 'Y', t//2) for t in range(z+1)]
    u = ('Y', z); P0 = 10*f*f
    E = [(zig[t], zig[t+1]) for t in range(z)] + [(zig[0], u)]
    assert sorted(a[1]+b[1] for a, b in E) == list(range(z+1))
    sX, sY = z//2+1, (z+1)//2
    sq = [(('X', a+sX), ('Y', b+sY)) for a, b in squares(f)]
    assert sorted(a[1]+b[1] for a, b in sq) == list(range(z+1, z+1+2*f*f))
    end = zig[-1]; j = (other(end[0]), end[1]+2*f*f+2)
    chain = [end, j] + climb(j, P0, max(3*f, f*f//40), 5)
    E += list(zip(chain, chain[1:]))
    places = set(zig) | {u} | set(chain)
    assert not (set(v for e in sq for v in e) & places), 'squares meet low part'
    assert chain[1][1]+chain[0][1] > z+2*f*f
    sums = [a[1]+b[1] for a, b in E]
    assert len(sums) == len(set(sums)), 'sums clash'
    return dict(places=places, edges=E, P0=P0, f=f, top=sX+f*f, free=f)

def W(data, t, hang):
    w = t
    for s, i in data['places']: w -= 2*max(t-i, 0)
    for a, b in data['edges']: w += max(2*t-a[1]-b[1], 0)
    for (pp, c) in hang:             # hanging single edge: low node at place pp, leaf at place c
        w += max(2*t-pp-c, 0) - 2*max(t-c, 0)
    return w

if __name__ == '__main__':
    worst_sq, worst_top, worst_p0 = 9, 9, 9; n = 0
    for f in (7, 20, 41):
        for start, sizes in ((start_A, (0, 1, 12, 13, f*f, 6*f*f, 6*f*f-1)), (start_B, (6*f*f, 6*f*f+1, 7*f*f))):
            for d in sizes:
                D = start(d, f); n += 1; P0 = D['P0']; lam = max(1, f*f//100)
                hang = [(0, P0 + (2*i+3)*lam) for i in range(60)]
                b = D['top']
                w0 = W(D, b, hang)
                worst_sq = min(worst_sq, w0/D['free']**2); assert abs(math.sqrt(w0)-D['free']) <= 1.0, (d, f, w0, D['free'])
                for t in range(b, P0+1, max(1, f*f//50)):
                    v = W(D, t, hang); worst_top = min(worst_top, v/(f*f))
                    assert v >= W(D, t, []), 'a hanging edge lowered W'
                for t in range(P0, P0+6*lam*1, max(1, lam//3)):
                    worst_p0 = min(worst_p0, W(D, t, hang)/(f*f))
    print('%d starts (A and B): sums and places as stated; at the top of the squares |sqrt W - free paths| <= 1' % n)
    print('least W/f^2 from the top of the squares to P0: %.2f (0.5 claimed); just above P0: %.2f (4 claimed)' % (worst_top, worst_p0))
    # hand-sized example for the report
    D = start_A(0, 10); P0 = D['P0']
    print('example: start A, d=0, f=10: W(top=%d)=%d, W(P0=%d)=%d; with a leaf edge v--%d: W(P0)=%d'
          % (D['top'], W(D, D['top'], []), P0, W(D, P0, []), P0+30, W(D, P0, [(0, P0+30)])))
    # section 4, "Steps": t/w at P0 with the printed f^2 = 10^12 Lambda and no hanging edge counted yet
    Lam = 1.0; f = 1e6; P0 = 10*f*f
    print('t/w at P0 when W = P0: %.2e * sqrt(Lambda)  (page says t/w <= 1e5 sqrt(Lambda) from P0 to T)' % (P0/math.sqrt(P0)/math.sqrt(Lam)))
