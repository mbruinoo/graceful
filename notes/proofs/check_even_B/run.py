import itertools, random, math, sys
from lib import *
rng = random.Random(7)
def rand(n): return [0]+[rng.randrange(i) for i in range(1, n)]
def fam(kind, n):
    p = [0]
    if kind == 'path': p += list(range(n-1))
    if kind == 'star': p += [0]*(n-1)
    if kind == 'legs':                      # path of hubs with many legs of 2
        q = 6; last = 0
        while len(p) < n:
            hub = len(p); p.append(last); last = hub
            for _ in range(q):
                p.append(hub); p.append(len(p)-1)
    if kind == 'bin': p += [(i-1)//2 for i in range(1, n)]
    if kind == 'broom':                     # root with many heavy children
        k = int(n**.5)
        for i in range(1, n): p.append(0 if (i-1) % k == 0 else i-1)
    if kind == 'recursive': return rand(n)
    return p[:n]
total = 0; fails = {}
def run(par, h, choose):
    global total
    R = build(par, h, choose, rng); bad, E, worst = check(R, total % 25 == 0); total += 1
    for b in bad: fails.setdefault(b, (len(par), h, str(choose), par[:30]))
    return E, worst
for n in range(2, 8):                        # every parent list, every h, three choices
    for p in itertools.product(*[range(i) for i in range(1, n)]):
        for h in range(2, n+1):
            for ch in ('first', 'last', 'random'):
                run([0]+list(p), h, ch)
print('all rooted parent lists to 7 nodes, every h: numberings', total, 'failed statements', fails); sys.stdout.flush()
t0 = total
for kind in ('path', 'star', 'legs', 'bin', 'broom', 'recursive'):
    for n in (30, 90, 200):
        for h in sorted({2, 3, 6, int(n**.5)+1, n//2}):
            for ch in ('first', 'last', 'random'):
                E, w = run(fam(kind, n), h, ch)
print('families 30..200 nodes: numberings', total-t0, 'failed statements', fails); sys.stdout.flush()
# the rounding lemma inside the construction: at the proof's threshold, and held as tight as the count allows
for kind in ('path', 'legs', 'recursive'):
    for n, h in ((40, 3), (70, 3)):
        M = n.bit_length(); p = fam(kind, n)
        res = []
        for name, ch in (('proof', ('round', 8*(M+1))), ('random', 'random')):
            E, w = run(p, h, ch); res.append((name, round(E, 1), w))
        print('  rounding', kind, n, h, '(name, measured E, largest |e|)', res, 'proof E', 8*M*(M+1))
print('failed statements', fails)
# the lemma alone, with rows that really are held
worst = 0
for trial in range(300):
    items, rows = rng.randint(2, 40), rng.randint(1, 12); B = rng.choice([1, 2, 3])
    cols = []; wts = []
    for i in range(items):
        o = []
        for k in range(rng.randint(2, 6)):
            rs = rng.sample(range(rows), min(rows, B))
            o.append({r: 1.0 for r in rs})
        cols.append(o); w = [rng.random()+.01 for _ in o]; wts.append([x/sum(w) for x in w])
    idx = rounding(cols, wts, 2*B)
    for r in range(rows):
        dev = sum(cols[i][idx[i]].get(r, 0) for i in range(items)) - sum(wts[i][k]*cols[i][k].get(r, 0) for i in range(items) for k in range(len(cols[i])))
        worst = max(worst, abs(dev)/(2*B))
print('lemma on 300 random instances: worst deviation / (2B) =', round(worst, 3))
assert not fails and worst < 1
# CONTROLS: each must FAIL
def control(name, want, trees, **kw):
    seen = set()
    for par, h in trees:
        R = build(par, h, 'random', rng, **kw)
        seen |= check(R)[0]
    print('control', name, '-> failed:', sorted(seen)); assert want in seen, name
hubs = [0]                                   # root with 150 legs of 2
for _ in range(150):
    hubs.append(0); hubs.append(len(hubs)-1)
heavy = [0]
def grow(v, depth):                          # lopsided tree for the spine order
    if depth == 0: return
    for k in range(3):
        c = len(heavy); heavy.append(v); last = c
        for _ in range(2): heavy.append(last); last = len(heavy)-1
    c = len(heavy); heavy.append(v); grow(c, depth-1)
grow(0, 12)
control('contacts go low with chance 1/2', 'low speed', [(hubs, 3)], pi_half=True)
control('spine walked at speed 1', 'fit', [(fam('legs', 200), 3)], spine_full_speed=True)
control('largest child first', 'open spine edges', [(heavy, 3)], largest_first=True)
# control: the measured E replaced by 0 (no rounding error allowed) must break the delta statements
R = build(fam('legs', 200), 3, 'first', rng)
late = sum(1 for tau, kind, k, col in R['items'] for v in ([R['spine'][k]] if kind == 0 else R['branches'][k][1]) if abs(R['time'][v]-tau) > 2)
print('control rounding error taken as 0 -> nodes further than delta=2 from their time:', late); assert late
# when does the bound drop below 4 sqrt n ?  (h = 2, d = 2)
for name, f in (('this page 56h(log+2)^2', lambda l: 2*l+112*(l+2)**2), ('writer 176h(log+2)^3', lambda l: 2*l+352*(l+2)**3)):
    l = 1
    while not (l > 8 and f(l) < 4*2**(l/2)): l += 1
    print(name, 'is below 4 sqrt(n) from about n = 2^%d' % l)
