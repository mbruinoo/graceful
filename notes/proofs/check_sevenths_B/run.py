import sys, random, time
from proof import *
KNOWN = {4:2,5:3,6:6,7:11,8:23,9:47,10:106,11:235,12:551,13:1301,14:3159,15:7741,16:19320,17:48629}
t0 = time.time()
def say(*a): print('[%4.0fs]' % (time.time()-t0), *a, flush=True)

# 1. base
tot = 0; bigger = {}
for n, ts in all_trees(17):
    if n in KNOWN: assert len(ts) == KNOWN[n], (n, len(ts))
    if 4 <= n <= 14:
        for a in ts:
            if is_Y(a, range(n)) is None: build(a); tot += 1
    elif n >= 15: bigger[n] = ts
say('base: all trees 4..14 except Y:', tot); assert tot == 5443

# 2. end pieces against their claimed sizes
for s in range(0, 401):
    a = tree(s=s); l = comet(0, [(v, [w for w in a[v] if w][0]) for v in a[0]])
    assert l[0][0] == 0 and check(a, l) == T(s)
def parts(a):
    return classify(a, 0, set(range(len(a))))
c = 0
for q in range(41):
    for r in range(41):
        a = tree(q=q, r=r); _, m, e, _, _ = parts(a); l = tqr(0, m, e)
        assert l[0][0] == 0 and check(a, l) == alpha(q, r), (q, r); c += 1
say('Prop 3 sizes exact for s <= 400; Prop 5 sizes exact for', c, 'pairs (q,r)')

# 3. section 3: sizes, bounds, exact size at s = 0
Skt = {}
def Size(k, s):
    if (k, s) not in Skt:
        a = tree(k=k, s=s); cps, _, _, p, _ = parts(a); l = copies(0, cps, p)
        assert l[0][0] == 0
        Skt[k, s] = check(a, l)
    return Skt[k, s]
short = []
for k in range(1, 61):
    for s in range(0, 101):
        v = Size(k, s)
        lb = 23*k/4+3*s/2-1 if k <= s else 11*k/2+7*s/4-1
        assert v >= lb, (k, s, v, lb)
    ex = (11*k+1)//2 if k % 2 else 11*k//2 - (k % 4 == 0)
    assert Size(k, 0) == ex, (k, Size(k, 0), ex)
    if Size(k, 0) < need(7*k+1): short.append(k)
assert short == [2, 4]
say('section 3: both bounds and the exact s=0 size hold for k<=60, s<=100; short only at k =', short)

# 4. finite lists
miss = []
for q in range(25):
    for r in range(25):
        for s in range(13):
            for t in range(9):
                n = 3*q+3*r+2*s+t+1
                if n >= 4 and q+r+2*s+3*t < 25 and alpha(q, r)+T(s)+t < need(n): miss.append((q, r, s, t, n))
big = [m for m in miss if m[4] >= 15]
say('end trees the formulas miss:', len(miss), '(Y among them:', (0,0,3,0,7) in miss, '); with n>=15 (only these are needed):', len(big), ', largest n', max(m[4] for m in miss))
for q, r, s, t, n in miss:
    if (q, r, s, t) == (0, 0, 3, 0): continue
    assert S.run(tree(q=q, r=r, s=s, t=t), 0, set(range(n)), need(n), False, 20000), ('end', q, r, s, t)
say('  all', len(miss)-1, 'besides Y have a numbering (search)')
for k in (2, 4):
    a = tree(k=k); l = S.run(a, 0, set(range(len(a))), need(len(a)), True, 20000); assert l
    say('  k=%d alone, z=0, size %d >= %d; numbers by node (z, then each copy c,v,w,v,w,v,w):' % (k, check(a, l), need(len(a))), [l[0][i] for i in range(len(a))])
box, box_lb, mixed = [], 0, []
for k in range(1, 10):
    for q in range(52):
        for r in range(52-q):
            for s in range((51-q-r)//2+1):
                if q+r == 0: continue
                n = 1+7*k+3*(q+r)+2*s
                join_ = 5*k+alpha(q, r)+T(s)
                bound = -((-(23*k+6*s-4))//4) if k <= s else -((-(22*k+7*s-4))//4)
                if join_ < need(n) and bound+alpha(q, r) < need(n): box_lb += 1
                if join_ < need(n) and Size(k, s)+alpha(q, r) < need(n):
                    box.append((k, q, r, s, n))
                    # sharper: keep k-j copies in section 3 (or none) and join the other j
                    if not any(Size(k-j, s)+alpha(q, r)+5*j >= need(n) for j in range(1, k)): mixed.append((k, q, r, s, n))
say('(k,q,r,s) missed by the computed sizes:', len(box), '(by the lower bounds:', box_lb, '); largest n', max(b[4] for b in box))
say('  of which still missed after also joining only j of the copies:', len(mixed))
assert max(q+r+2*s for k, q, r, s, n in box) < 52
for k, q, r, s, n in box:
    a = tree(k=k, q=q, r=r, s=s)
    assert S.run(a, 0, set(range(n)), need(n), True, 20000), ('box', k, q, r, s)
say('  all', len(box), 'have a numbering with z=0 (search)')

# 5. whole argument end to end
rng = random.Random(1)
def relabel(a):
    n = len(a); p = list(range(n)); rng.shuffle(p); b = [None]*n
    for u in range(n): b[p[u]] = [p[v] for v in a[u]]
    return b
USED.clear(); c = 0
for n in (15, 16, 17):
    for a in bigger[n]: build(a); c += 1
say('all trees on 15..17 nodes:', c, USED)
USED.clear(); c = 0
for _ in range(6000):
    k = rng.choice([1,2,3,4,5,6,7,8,9,10,11,13]); q = rng.choice([0,0,1,2,3,5]); r = rng.choice([0,0,1,2,4,7]); s = rng.choice([0,1,2,3,5,9,20]); t = rng.choice([0,0,1,2,6])
    if 1+7*k+3*q+3*r+2*s+t >= 15: build(relabel(tree(k, q, r, s, t))); c += 1
for k, q, r, s, n in box:
    build(relabel(tree(k, q, r, s, rng.choice([0,1,3])))) ; c += 1
for q, r, s, t, n in big: build(relabel(tree(0, q, r, s, t))); c += 1
say('centre trees:', c, USED)
USED.clear()
for i in range(1500):
    n = rng.randint(15, 300); a = [[]]
    mode = i % 3
    for v in range(1, n):
        p = rng.randrange(v) if mode == 0 else (rng.randrange(max(0, v-3), v) if mode == 1 else int(v*rng.random()**4))
        a.append([p]); a[p].append(v)
    if is_Y(a, range(n)) is None: build(a)
say('random trees to 300 nodes: 1500', USED)

Y = tree(s=3)
g = next(f for f in itertools.permutations(range(7)) if len({abs(f[u]-f[v]) for u in range(7) for v in Y[u]}) == 6)
say('Y graceful (nodes: z, then v,w,v,w,v,w):', list(g))

# 6. controls: each of these must fail
def must_fail(name, fn):
    try: fn()
    except AssertionError: say('control fails as it should:', name); return
    raise SystemExit('CONTROL DID NOT FAIL: '+name)
Y = tree(s=3)
def c1():
    A, B = [0, 2, 4, 6], [1, 3, 5]     # the two colours of Y: all 4! 3! numberings
    best = max(len({abs(f[u]-f[v]) for u in range(7) for v in Y[u]})
               for p in itertools.permutations(range(4)) for q in itertools.permutations(range(4, 7))
               for f in [dict(zip(A+B, p+q))])
    assert best == 5, best
    assert best >= 6, 'exhaustive maximum is 5'
must_fail('Y with 6 lengths, bipartite', c1)
def c2():
    # gluing two parts at a node without the shift by |A1|-1
    a = tree(s=1, t=3); l1 = star(0, parts(a)[4]); l2 = comet(0, parts(a)[3])
    f = dict(rev(l1)[0]); f.update(l2[0]); check(a, (f, l1[1] | l2[1]))
must_fail('gluing with the shift left out', c2)
def c3():
    a = tree(k=3); cps = parts(a)[0]; l = copies(0, cps, []); f = dict(l[0]); u, v = cps[0][0], cps[1][0]; f[u] = f[v]
    check(a, (f, l[1]))
must_fail('checker on a repeated number', c3)
def c4():
    # section 3 without the shift pi for even k
    for k in (6, 8, 10):
        a = tree(k=k); l = copies(0, parts(a)[0], [])
        f, low = rev(l); av = 3*k+1
        for j, (c, legs) in enumerate(parts(a)[0]):
            for h, (v, w) in enumerate(legs): f[w] = av + k + 3*j + h
        assert check(a, (f, low)) >= need(len(a)), 'short without pi'
must_fail('section 3 with pi = identity at even k', c4)
def c5():
    a = tree(q=2, r=4); _, m, e, _, _ = parts(a); assert check(a, tqr(0, m, e)) >= alpha(2, 4)+1
must_fail('Prop 5 claimed one larger', c5)
def c6():
    a = tree(s=3); assert check(a, comet(0, parts(a)[3])) >= need(7)
must_fail('Y through the formulas', c6)
say('DONE')
