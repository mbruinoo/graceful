#!/usr/bin/env python3
"""A second look at the table of starts, on actual trees.

For random trees the questions of starts.py are answered from the tree itself. Then the start
it gives is put on the tree and tested FROM THE EDGES, with code that shares nothing with the
search: numbers different, v on 0 or N, each place 0..h-1 paid once, filled ends, every node
on the right allowed, a spare, lengths between low nodes different, and the parity sum."""
import random, sys
import starts as st

SMALL = 6                     # "bad": at least this many small non-leaf neighbours

def make(rng, par):
    """A random tree with a named node 0 and a feeder f with many leaves."""
    adj = {0: []}
    def add(p):
        x = len(adj); adj[x] = [p]; adj[p].append(x); return x
    core = rng.randint(3, 14)
    for _ in range(core):
        xs = list(adj); add(rng.choice(xs[-4:] if rng.random() < .6 else xs))
    for _ in range(rng.randint(0, 2)):              # bad nodes
        b = rng.choice(list(adj))
        for _ in range(SMALL + 4):
            c = add(b)
            for _ in range(2 * rng.randint(1, 2) if par else rng.randint(1, 3)): add(c)
    for _ in range(rng.randint(0, 6)): add(rng.choice(list(adj)))
    f = rng.choice([x for x in adj if x < core + 1])
    for _ in range(40 + rng.randint(0, 1)): add(f)
    if par:                                          # all but a few degrees odd
        ev = [x for x in adj if len(adj[x]) % 2 == 0]
        rng.shuffle(ev)
        keep = rng.choice([0, 1, 1, 2, 2, 3, 3, 4, 5])
        for x in ev[keep:]: add(x)
    return adj, f

def nonleaf(adj, x): return len(adj[x]) > 1

def follow(adj, f, opt, rng):
    n = len(adj)
    small = lambda x: nonleaf(adj, x) and len(adj[x]) <= 6 and x != f and \
        (not opt['parity'] or (len(adj[x]) % 2 == 1 and all(len(adj[y]) % 2 for y in adj[x] if y != bx[0])))
    bx = [None]
    def kind(x):
        bx[0] = x
        sm = [y for y in adj[x] if small(y) and f not in adj[y] or (x == f and small(y))]
        d = len(adj[x])
        if len(sm) >= SMALL: return 'bad1' if opt['parity'] and d % 2 == 0 else 'bad0'
        if d == 1: return 'leaf'
        if d == 2: return 'd2'
        return 'd3' if d % 2 or not opt['parity'] else 'd4'
    def below(x, par, k):       # neighbours in the order the questions suppose
        ys = [y for y in adj[x] if y != par]
        rng.shuffle(ys)
        if k.startswith('bad'):
            bx[0] = x
            ys = [y for y in ys if small(y) and f not in adj[y]]
        else: ys.sort(key=lambda y: (not nonleaf(adj, y) or y == f))
        return ys
    s = st.S(); s.f_even = (len(adj[f]) % 2 == 0) if opt['parity'] else None
    s.add(None); m = {0: 0}
    def fill(t, x, k):          # map the newly listed neighbours
        par = m[t.par[x]] if t.par[x] is not None else None
        ys = below(m[x], par, k)
        for c, y in zip(t.ch[x], ys):
            m[c] = y
            if t.ch[c]:
                zs = [z for z in adj[y] if z != m[x]]
                for a, b in zip(t.ch[c], zs): m[a] = b
    k = kind(0)
    if f == 0:
        if opt['parity']: k = 'd4' if len(adj[0]) % 2 == 0 else 'd3'
        else: k = 'd3'
    st.give(s, 0, k, opt)
    if f == 0: s.f = 0
    fill(s, 0, k)
    if f == 0 and opt['endhub']: 
        if kind(m[1]) in ('leaf', 'bad0', 'bad1'):
            ys = [y for y in adj[0] if kind(y) not in ('leaf', 'bad0', 'bad1')]
            if not ys: return None
            rest = [y for y in adj[0] if y != ys[0]]; rest.sort(key=lambda y: not nonleaf(adj, y))
            for c, y in zip(s.ch[0], [ys[0]] + rest): m[c] = y
    while True:
        r = st.cached(s, opt)
        if r: return s, r, m
        if opt['endhub'] and 'bad' in s.kind: return 'far'
        if st.dead(s, opt): return 'small'
        b = st.branch(s, opt)
        if b is None: return 'stuck'
        hit = None
        for lab, t in b:
            w = lab.split()
            if lab.startswith('f not next to'):
                if f not in adj[m[int(w[-1])]]: hit = t
            elif lab.startswith('f = '):
                x = int(w[-1]); c = t.f
                if f in adj[m[x]]:
                    hit = t
                    old = m.get(c); m[c] = f
                    for c2 in t.ch[x]:            # keep the others different from f
                        if c2 != c and m.get(c2) == f: m[c2] = old
            else:
                x = int(w[0]); k = kind(m[x])
                if w[-1] == k: hit = t; fill(t, x, k)
        if hit is None: return 'no answer fits: ' + '; '.join(l for l, _ in b)
        s = hit

def verify(adj, f, opt, s, r, m, rng):
    pos, p, h, slots = r
    n = len(adj); N = n - 1 + 1000                  # room
    if opt['parity']:                               # N has the true parity: n-1
        N = n - 1 + 1000
    num, side = {}, {}
    extra = {}
    for x, (sd, k) in pos.items():
        y = f if x == 'f' else extra.setdefault(x, ('c', x)) if isinstance(x, str) else m[x]
        assert y not in num, 'node twice'
        num[y] = k if sd == 'L' else N - k; side[y] = sd
    assert len(set(num.values())) == len(num)
    assert num[0] in (0, N) and num[f] == p and side[f] == 'L'
    pays = []; low = []
    E = [(a, b) for a in num if not isinstance(a, tuple) for b in adj[a] if b in num and str(a) < str(b)]
    if extra: E.append((extra['c*'], extra['x*']))
    for a, b in E:
        if side[a] == side[b]:
            assert side[a] == 'L', 'edge on the right'
            low.append(abs(num[a] - num[b]))
        else: pays.append(N - abs(num[a] - num[b]))
    right = {N - num[y] for y in num if side[y] == 'R'}
    y0 = h - p
    free = [y for y in range(y0) if y not in right]
    pays += [y + p for y in free]
    assert sorted(pays) == list(range(h)), (sorted(pays), h)
    assert max(right | {0}) < y0 and free == sorted(slots)
    assert set(range(p)) <= set(num.values())
    assert len(set(low)) == len(low), 'low lengths'
    for y in num:
        if side[y] == 'R' and not isinstance(y, tuple):
            sm = [z for z in adj[y] if nonleaf(adj, z) and len(adj[z]) <= 6 and z != f]
            sm = [z for z in sm if f not in adj[z] and (not opt['parity'] or
                  (len(adj[z]) % 2 and all(len(adj[q]) % 2 for q in adj[z] if q != y)))]
            assert len(sm) < SMALL, 'bad node on the right'
    if opt['spare']:
        assert extra or any(side[y] == 'R' and any(z not in num for z in adj[y]) for y in num)
    if opt['parity']:
        W = [x for x in adj if len(adj[x]) % 2 == 0]
        if all(x in num for x in W):
            par = lambda x: num[x] if side[x] == 'L' else (n - 1) - (N - num[x])
            assert sum(par(x) for x in W) % 2 == 0, 'parity'
            return 'tight'
    return 'ok'

if __name__ == '__main__':
    rng = random.Random(5)
    total = int(sys.argv[1]) if len(sys.argv) > 1 else 4000
    for name, opt in st.RUNS:
        cnt = {}
        for _ in range(total):
            adj, f = make(rng, opt['parity'])
            if not nonleaf(adj, 0): cnt['v is a leaf'] = cnt.get('v is a leaf', 0) + 1; continue
            if opt['endhub'] and f != 0:
                d = {0: None}; q = [0]
                for x in q:
                    for y in adj[x]:
                        if y not in d: d[y] = x; q.append(y)
                if any(nonleaf(adj, y) for y in adj[f] if y != d[f]):
                    cnt['f is no end hub'] = cnt.get('f is no end hub', 0) + 1; continue
            if opt['far']:                         # put f at the end of a new long path
                adj2 = {x: list(v) for x, v in adj.items()}
                g = max(adj2) + 1; x = rng.choice(list(adj2))
                for i in range(6):
                    adj2[g] = [x]; adj2[x].append(g); last = x; x = g; g += 1
                    k = 2 if opt['parity'] and i < 5 else 0
                    for _ in range(1 if opt['parity'] else 0):
                        adj2[g] = [x]; adj2[x].append(g); g += 1
                for _ in range(41): adj2[g] = [x]; adj2[x].append(g); g += 1
                adj, f = adj2, x
            r = follow(adj, f, opt, rng)
            if isinstance(r, tuple): r = verify(adj, f, opt, *r, rng)
            cnt[str(r)] = cnt.get(str(r), 0) + 1
        print('%-20s' % name, dict(sorted(cnt.items())), flush=True)
