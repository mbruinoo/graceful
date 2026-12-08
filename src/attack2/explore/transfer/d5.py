"""E10: diameter-5 trees by H-H branch transfer, buildability by leaf removal.
usage: python3 d5.py NTREES NMIN NMAX SEED"""
import sys, random
from collections import Counter
from tlib import d4_chain, graceful, peel_batch, graft_star_at_zero, complement
N, lo, hi, seed = map(int, sys.argv[1:5]); rng = random.Random(seed)

def base(ua, va):
    """ua: arm sizes at u (>=0, 0 = leaf), va: at v, len(va) even, len(ua)+len(va) odd.
    Returns (m, E) with u at 0, v at top, or None."""
    d = len(ua) + len(va)
    for att in range(1500):
        # positions: v-arms in pairs at pair positions (2j, 2j+1); zeros last (the chain needs that)
        pos = [i for i in range(0, d - 1, 2)]; rng.shuffle(pos)
        vv = va[:]; uu = ua[:]; rng.shuffle(vv); rng.shuffle(uu)
        if att % 2:   # H-H flavour: odd sizes early, zeros last
            pos.sort(); vv.sort(key=lambda s: (s == 0, s % 2 == 0), reverse=True)
            uu.sort(key=lambda s: (s == 0, s % 2 == 0, rng.random()), reverse=True)
            if not any(x == 0 for x in vv): pos = pos[:len(va) // 2][::-1] if rng.random() < .5 else pos
        vp = sorted(pos[:len(va) // 2])
        slots = [None] * d
        for p in vp:
            slots[p], slots[p + 1] = ('v', vv.pop()), ('v', vv.pop())
        free = [i for i in range(d) if slots[i] is None]
        for i in free: slots[i] = ('u', uu.pop())
        sizes = [s for _, s in slots]
        kpos = [i for i in range(d) if sizes[i] > 0]
        if kpos and kpos[-1] != len(kpos) - 1: continue      # zeros must be last
        k = len(kpos); beta = d - k
        r = d4_chain(sizes[:k], [rng.choice(['outer', 'inner', 'random']) for _ in range(k)], beta)
        if not r: continue
        n, E, S = r; vlab = n + 1
        vset = {S[i] for i in range(d) if slots[i][0] == 'v'}
        E2 = [(vlab, b) if a == 0 and b in vset else (a, b) for a, b in E] + [(0, vlab)]
        m = n + 1; assert graceful(m, E2)
        return m, E2
    return None

c = Counter(); items = []; meta = []
while len(items) < N:
    target = rng.randint(lo, hi)
    ua, va = [], []
    tot = 2
    while tot < target:
        s = rng.choice([0, rng.randint(1, 4), rng.randint(1, 15)])
        (ua if rng.random() < 0.5 else va).append(s); tot += s + 1
    if not any(ua) or not any(va): continue
    A, B = len(ua), len(va)
    graft = None
    if A % 2 == 1 and B % 2 == 0: pass
    elif A % 2 == 0 and B % 2 == 1: ua, va = va, ua
    elif A % 2 == 0 and B % 2 == 0: graft = ('u', ua.pop(rng.randrange(A)))
    else: graft = ('v', va.pop(rng.randrange(B)))
    r = base(ua, va)
    if r is None: c['nogen'] += 1; continue
    m, E = r
    if graft:
        side, s = graft
        if side == 'v': m, E = complement(m, E)
        m, E = graft_star_at_zero(m, E, s)
        if side == 'v': m, E = complement(m, E)
    assert graceful(m, E)
    items.append((m, E)); meta.append((A, B, graft))
res = peel_batch(items, 3, 1000)
for (m, E), mt, rr in zip(items, meta, res):
    c[('Apar', mt[0] % 2, 'Bpar', mt[1] % 2, rr.split()[0])] += 1
    if not rr.startswith('B'): print('NOT', mt, rr, sorted(E))
print('vertices', min(m for m, e in items) + 1, '-', max(m for m, e in items) + 1, dict(c))
