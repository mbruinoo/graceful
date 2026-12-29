# LONG_ARMS_12.md section 3: an end stretch in THREE pieces has its root on top at any t in [3a, s - 2a] (no hole).
#   python3 three.py check            exact check of the conditions of page eight at many t, a, and after joining
#   python3 three.py cert a w seed f  two equal end stretches under a parent stretch, at a place the two-piece rule misses
import sys, random
from fractions import Fraction as Q
sys.path.insert(0, '../longarms6')
import ride

def stretch3(s, t, a):
    """pieces of lengths a (holds the root), s - t, t - a; from the bottom: third, first, second"""
    assert 3*a <= t <= s - 2*a
    S = ride.empty(); p0 = ride.new(S, a); p1 = ride.new(S, s - t); p2 = ride.new(S, t - a)
    S['order'] = [p2, p0, p1]; S['root'] = p0
    S['edges'] = [[p0, (p0, 'bot', 0), (p1, 'free', 1)], [p2, (p1, 'bot', 0), (p2, 'free', 1)]]
    return S

def conditions(S, m, rootend=True):
    """(a)-(d) of page eight section 2 for a labelling with its root on top (all pieces at least m long)"""
    total, margin = ride.check(S); assert margin >= m
    at = {b: i for i, b in enumerate(S['order'])}; R = S['root']
    ends = {}
    for lv, x, y in S['edges']:
        i, j = sorted((at[x[0]], at[y[0]]))
        if i <= at[R] < j: assert 'free' in (x[1], y[1]), '(a)'
        if 'free' not in (x[1], y[1]):
            assert (x[0] in S['junction']) != (y[0] in S['junction']) and j == i + 1, '(b)'
        for e in (x, y): ends.setdefault(e[0], {})[e[2]] = e[1]
    for b in S['order']:
        if b in S['junction']: continue
        k = dict(ends.get(b, {}))
        if b == R: assert 1 not in k; k[1] = 'top'
        v = list(k.values()); assert v.count('free') < 2 and (len(v) < 2 or 'free' in v or v[0] != v[1]), '(c)'
        assert S['ln'][b] >= m, 'short piece'
    return total

def check():
    rng = random.Random(1); n = 0
    for _ in range(3000):
        s = Q(rng.randrange(400, 4000)); a = Q(rng.randrange(1, int(s)//8)) if _ % 3 else s/400
        t = rng.choice((3*a, s - 2*a, s/2, s/2 + a/3, Q(rng.randrange(int(3*a)+1, int(s - 2*a)))))
        S = stretch3(s, t, a); assert conditions(S, a) == s and ride.rootpos(S) == t; n += 1
    print('one end stretch: %d places (3a to s - 2a, middle included): conditions (a)-(d) hold' % n)
    # joined: parent child from stretch3, other child free; the result must again satisfy the conditions
    n = 0
    for _ in range(3000):
        w = Q(rng.randrange(1, 10)); a = 2*w                              # a >= m(N) + w
        s1, s2 = Q(rng.randrange(400, 800)*int(w)), Q(rng.randrange(400, 800)*int(w))
        above = rng.random() < .5; t = rng.choice((s1/2, s1/2 + w, Q(rng.randrange(int(3*a)+1, int(s1-2*a)))))
        x = s1 + w - t if above else s2 - t
        if not a <= x <= s2 - a: continue
        Z = ride.join(stretch3(s1, t, a), ride.whole(s2), w, above)
        conditions(Z, a - w); n += 1
    print('one junction above it: %d joins satisfy (a)-(d), free points at least a - w inside' % n)
    bad = 0
    for t, a in ((Q(1, 2), Q(1, 5)),):                                    # control: a too long for the pieces
        S = ride.empty()
        try:
            stretch3(Q(1), t, a); bad += 1
        except AssertionError: pass
    S = stretch3(Q(100), Q(50), Q(5)); S['edges'][1][0] = S['edges'][0][0]
    try: ride.check(S); bad += 1
    except AssertionError: pass
    print('controls accepted: %d (must be 0)' % bad)

def cert(a, w, seed, path):
    """two end stretches of equal length 1 under a parent stretch w: root place w + 1/2 (both two-piece orders miss it)"""
    s = Q(1); P = stretch3(s, s/2, a); Z = ride.join(P, ride.whole(s), w, True); conditions(Z, min(a - w, w))
    assert ride.rootpos(Z) == w + s/2
    with open(path, 'w') as f:
        print('# equal end stretches, parent %s, root at %s, %d blocks' % (w, ride.rootpos(Z), len(Z['order'])), file=f)
        ride.write_cert(Z, f)
    print('cert written:', path)

if __name__ == '__main__':
    if sys.argv[1] == 'check': check()
    else: cert(Q(sys.argv[2]), Q(sys.argv[3]), sys.argv[4], sys.argv[5])
