"""Sections 6 and 7 as ONE piece: from the state Lemma 3 leaves to the last leaf, every number and length checked.
Scaled: W about 250, mu = 80, S = 1024, d in {85, 97, 109} (so there are holes), Z = 1.5 million, F = 600 leaves per donor and class.
Kept: the rule of signs, (2), sizes above 4I and at most Z, forbidden depths, all steps of 6.3, all of section 7.
Parameters go up to Z/20 on shortened edges and Z/8 elsewhere. With Z/64, as on the page, there is at times no room at this size,
because 4I is not small against Z/64 here (seeds 7, 8, 10, 12 stopped with "no room"); the page has Z/256 > 39000(nu+I+1)-1."""
import random, sys
seed = int(sys.argv[1]); R = random.Random(seed)
mu, S, DS = 80, 1024, (85, 97, 109); W = R.randint(230, 300); I = 8*W; Z = 1500000; M1 = Z + S; M = M1 + 1; F = 600
# sites: (ref, offset) -> leaves that must remain for section 7
left = {}
for ref in 'ab':
    for i in range(-mu, mu + 1): left[ref, i] = 4*F + R.randint(40, 400)
    for d in DS:
        for i in (d, -d, 2*d, -2*d): left[ref, i] = R.randint(0, 3000)
    for i in range(-W, W + 1):
        if (ref, i) not in left and R.random() < .6: left[ref, i] = R.choice([0, 1, 2, 3, 7, 50, 51, 400, 401])
while (sum(left.values()) + 2*M - 1) % 4: left['a', R.randint(-mu, mu)] += 1
Q = sum(left.values()) + 2*M - 1; a = 4*(W + 5); b = a + Q; assert 2*M < Q and 2*Z < Q
inp = bytearray(Q + 1); out = bytearray(Q + 1); used = {}
for c in range(I, Q - I + 1): inp[c] = out[c] = 1
num = lambda s: (a if s[0] == 'a' else b) + 4*s[1]
def leaf(s, x, want):
    """a leaf with number a+x at the site s; its length must be `want`"""
    l = abs(a + x - num(s)); assert l == want and inp[x] and out[l]; inp[x] = out[l] = 0; used[s] = used.get(s, 0) + 1
side = lambda sd, j: j if sd == 'L' else Q - j
def move(sd, j, td, l):                        # (4), offsets in units of four
    i, r = divmod(j - l if sd == 'L' else l - j, 4); assert r == 0
    leaf(('a' if sd == td else 'b', i), side(sd, j), side(td, l))
# ---- 6.3, steps 1 to 4
need = [len([v for v in range(0, Z//4 + 1, 3) if I <= 4*v + e <= Z]) for e in range(4)]; tot = sum(need)
cap = [R.randint(tot//3 + 4, tot//2) for _ in DS]; cap0 = cap[:]; share = [[0]*3 for _ in range(4)]   # deal the units first, then sort by d
for e in range(4):
    for g in range(3): share[e][g] = min(cap[g], need[e]//3 + (2 if g < 2 else 0)); cap[g] -= share[e][g]
    share[e][2] += need[e] - sum(share[e])
unit = [sum(share[e][g] for e in range(4)) for g in range(3)]; assert all(unit[g] <= cap0[g] for g in range(3))
trip = [{} for _ in range(4)]; forb = set(); swap = []; nh = 0
for e in range(4):
    ds = [DS[g] for g in range(3) for _ in range(share[e][g])]; assert ds == sorted(ds)
    vs = [v for v in range(0, Z//4 + 1, 3) if I <= 4*v + e <= Z]; trip[e] = dict(zip(vs, ds)); cov = set()
    for v, d in trip[e].items():
        for t in (v, v + d, v + 2*d): assert t not in cov and 4*t + e <= M1; cov.add(t)
    holes = [v for v in range(M1//4 + 1) if I + 2*S < 4*v + e < M1 - 2*S and v not in cov]; nh += len(holes); lent = set(); dist = set()
    assert len(holes) <= DS[2] - DS[0]
    for y in holes:
        x = next(x for x in range(y, y + mu + 1) if x in trip[e] and x not in lent and x - y not in dist); lent.add(x); dist.add(x - y)
        d = trip[e].pop(x); swap.append((e, y, x, d)); forb.update(4*t + e for t in (y, x, x + d, x + 2*d))
# ---- Lemma 4
coord = []; ref = []; edges = []; size = set(); bad = set(forb)
def new(c, free=True):
    assert I <= abs(c) <= Z and abs(c) not in size and abs(c) not in forb; size.add(abs(c)); coord.append(c); ref.append('a' if c > 0 else 'b'); return len(coord) - 1
def choose(forms, sg, top):
    for _ in range(100000):
        x = sg*4*R.randint(I//4, top//4); f = [g(x) for g in forms]; s = [abs(t) for t in f]
        if min(s) <= 4*I or max(s) > Z: continue
        if any(t in size or 2*t in size or 4*t in size or t % 2 == 0 and t//2 in size or t % 4 == 0 and t//4 in size for t in s): continue
        if any(t in forb or t % 2 == 0 and t//2 in forb or t % 4 == 0 and t//4 in forb for t in s): continue
        if any(p == q or p == 2*q or p == 4*q for i, p in enumerate(s) for j, q in enumerate(s) if i != j): continue
        return f
    assert False, "no room"
def randtree(n):
    ch = [[] for _ in range(n)]
    for i in range(1, n): ch[R.randint(max(0, i - R.choice([1, 2, 6])), i - 1)].append(i)
    return ch
def height(ch, v): return 1 + max((height(ch, c) for c in ch[v]), default=-1)
old = []
for s in left: old.append(s)
free = [i for i in range(-W, W + 1) if i and ('b', i) not in left]; R.shuffle(free)
for i in free: old.append(('b', i))
def oldnode(s): coord.append(4*s[1]); ref.append(s[0]); return len(coord) - 1
node = {s: oldnode(s) for s in old}; nold = len(coord); keep = []; newedges = []; jobs = []
def hang(v, kids):                              # kids: list of rooted trees (ch, root)
    """children left out at node v, (2) is assumed at old nodes"""
    st = [(v, kids)]
    while st:
        v, kids = st.pop(); p = coord[v]; sg = 1 if p > 0 else -1; kids = sorted(kids, key=lambda k: height(*k))
        def add(par, c, k, skip=None):
            i = new(c); newedges.append((par, i)); st.append((i, [(k[0], g) for g in k[0][k[1]] if g != skip])); return i
        if p == 0:
            for k in kids: add(v, choose([lambda x: x], R.choice((1, -1)), Z//8)[0], k)
            continue
        if len(kids) % 2:
            k = kids.pop(); ch = k[0]
            if height(*k) >= 2:
                c1 = max(ch[k[1]], key=lambda t: height(ch, t)); c2 = max(ch[c1], key=lambda t: height(ch, t))
                x, y, z = choose([lambda x: x, lambda x: p - x, lambda x: p - 2*x], sg, Z//8)
                i = add(v, x, k, c1); i = add(i, y, (ch, c1), c2); add(i, z, (ch, c2))
            else:
                assert v >= nold, "(2) fails"; assert p % 4 == 0 or height(*k) == 0; assert p % 2 == 0; add(v, p//2, k)
        while kids:
            k, k2 = kids.pop(), kids.pop(); x, y = choose([lambda x: x, lambda x: p - x], sg, Z//8); add(v, x, k); add(v, y, k2)
for t in range(min(12, len(free)//2)):          # shortened edges
    U1, U2 = node['b', free[2*t]], node['b', free[2*t + 1]]; L0 = abs(coord[U1] - coord[U2]); e1, e2 = U1, U2
    for _ in range(R.randint(1, 3)):
        p, q = coord[e1], coord[e2]; f = [lambda s, c=c, k=k: c + k*s for c, k in ((0, 1), (p, -1), (p, -2), (0, 7), (p, -9), (p, -16), (0, 3), (q, -3), (q, -6), (0, 5), (q, -11), (q, -16))]
        c = choose(f, 1 if p > 0 else -1, Z//20)
        for r in range(2):
            v = (e1, e2)[r]
            for t2 in c[6*r:6*r + 6]: i = new(t2); newedges.append((v, i)); v = i; jobs.append(i)
            if r == 0: e1 = v
            else: e2 = v
    keep.append((e1, e2, L0))
for i in jobs:
    if R.random() < .3: hang(i, [(randtree(R.randint(1, 5)), 0) for _ in range(R.randint(1, 4))])
for s in R.sample(old, 60):
    kids = [(randtree(R.randint(1, 9)), 0) for _ in range(R.randint(1, 5))]
    if len(kids) % 2 and max(height(*k) for k in kids) < 2: kids.append(([[]], 0))
    hang(node[s], kids)
where = lambda i: (a if ref[i] == 'a' else b) + coord[i]
for i in range(nold, len(coord)): x = where(i) - a; assert inp[x]; inp[x] = 0
for u, v in newedges: l = abs(where(u) - where(v)); assert out[l]; out[l] = 0
for u, v, L0 in keep: assert abs(where(u) - where(v)) == L0
nnew = len(coord) - nold
for j in range(I, Z + 1): assert inp[j] + inp[Q - j] == out[j] + out[Q - j] >= 1
# ---- 6.3, the matching
for e, y, x, d in swap:
    for p, q in ((y, x), (x + d, x + 2*d)):
        for sd in 'LH': move(sd, 4*p + e, sd, 4*q + e); move(sd, 4*q + e, sd, 4*p + e)
free_ = lambda arr, j: [(sd, j) for sd in 'LH' if arr[side(sd, j)]]
for e in range(4):
    for v, d in trip[e].items():
        A = [t for c in (v, v + d, v + 2*d) for t in free_(inp, 4*c + e)]; B = [t for c in (v, v + d, v + 2*d) for t in free_(out, 4*c + e)]
        m = max(len(free_(inp, 4*c + e)) for c in (v, v + d, v + 2*d)); assert len(A) == len(B)
        for i, t in enumerate(A): move(*t, *B[(i + m) % len(B)])
for g, d in enumerate(DS): assert max(used.get((r, i), 0) for r in 'ab' for i in (d, -d, 2*d, -2*d)) <= 6*unit[g]
blocks = 0
for lo, hi in ((I, I + 2*S), (M1 - 2*S, M1)):
    for e in range(4):
        vs = [v for v in range(lo//4, hi//4 + 1) if lo <= 4*v + e <= hi]
        for s in range(0, len(vs), mu + 1):
            A = [t for v in vs[s:s + mu + 1] for t in free_(inp, 4*v + e)]; B = [t for v in vs[s:s + mu + 1] for t in free_(out, 4*v + e)]; assert len(A) == len(B); blocks += 1
            for t, w in zip(A, reversed(B)): move(*t, *w)
assert all(inp[j] == inp[Q - j] == out[j] == out[Q - j] == (M <= j) for j in range(I, M + 50)) and sum(inp) == sum(out) == Q - 2*M + 1 == sum(left.values())
d6 = max(used.get((r, i), 0) for r in 'ab' for i in range(-mu, mu + 1)); assert d6 <= 2*blocks + 8
# ---- section 7
use7 = dict(left)
def leaf7(s, x, l): leaf(s, x, l); use7[s] -= 1; assert use7[s] >= 0
h = Q//2; offs = sum(i*c for (r, i), c in left.items())
leaf7(('b', 1) if offs % 2 else ('a', 0), h + 2, h + 2)
leaf7(('b', 0) if sum(c for (r, i), c in use7.items() if r == 'b') % 2 else ('a', 0), h, h); leaf7(('a', 0), h - 2, h - 2)
cls = [[j for j in range(M, h) if j != h - 2 and j % 4 == e] for e in range(4)]; quota = [2*len(c) for c in cls]; assert max(quota) - min(quota) <= 4
al = [dict.fromkeys(left, 0) for _ in range(4)]; rem = dict(use7); D = range(-mu, mu + 1)
for e in range(4):
    for r in 'ab':
        for i in D: al[e][r, i] += F; rem[r, i] -= F
for s in rem:
    if rem[s] % 2: al[0][s] += 1; rem[s] -= 1
room = [quota[e] - sum(al[e].values()) for e in range(4)]; assert min(room) >= 0 and all(t % 2 == 0 for t in room); e = 0
for s in R.sample(list(rem), len(rem)):
    while rem[s]:
        while room[e] == 0: e += 1
        t = min(rem[s], room[e]); al[e][s] += t; rem[s] -= t; room[e] -= t
assert sum(room) == 0
r_ = -(-W//mu); most = 0
def hall(ds):
    n = len(ds) + 1; to = {}; fr = {}
    for d in ds:
        x = -d % n; fh = [t for t in range(n) if t not in fr][:2] if n < 50 else None
        if fh is None:
            fh = []; t = len(to)
            for t in range(n):
                if t not in fr: fh.append(t)
                if len(fh) == 2: break
        u, v = fh; tails = set()
        while True:
            t = (u - x) % n; assert t not in tails; tails.add(t)
            if t not in to: to[t] = u; fr[u] = t; lab[t] = d; break
            w = to[t]; to[t] = u; fr[u] = t; del fr[w]; d, lab[t] = lab[t], d; u, v, x = v, w, (w - t) % n
    return to
for e in range(4):
    A = al[e]; C = cls[e]; n = len(C); pos = 0
    def go(s, sd, i):                           # physical parent s takes the input with index i on side sd
        r, d = s; k = i - d if sd == 'L' else i + d; td = sd if r == 'a' else 'LH'[sd == 'L']
        leaf7(s, side(sd, C[i]), side(td, C[k])); A[s] -= 1; assert A[s] >= 0; return td, k
    for opp, dirc in (('b', 'a'), ('a', 'b')):
        far = [s for s in A if s[0] == opp and abs(s[1]) > mu and A[s] > 1]; ds = [s[1] for s in far for _ in range(A[s]//2)]; R.shuffle(ds); p = len(ds); lab = {}
        s0 = sum(A.values()); start = pos; O = pos + W; to = hall(ds)
        assert len(set(to)) == len(set(to.values())) == p
        for i, hd in to.items():
            d = lab[i]; assert (i - d - hd) % (p + 1) == 0
            go((opp, d), 'L', O + i); go((opp, d), 'H', O + i - d)
        end = O + p + W + 1; single = [s for s in A if s[0] == dirc and abs(s[1]) > mu and A[s] % 2]; RG = 40*W; taken = set(); x0 = end
        for s in single:
            d = s[1]; q, m = divmod(abs(d), r_); st = [q + 1]*m + [q]*(r_ - m); cyc = [0, -d]
            for t in st: cyc.append(cyc[-1] + (t if d > 0 else -t))
            assert cyc[-1] == 0; cyc.pop(); cyc = [c for i, c in enumerate(cyc) if i == 0 or c != cyc[i - 1]]
            while any(x0 + W + c in taken for c in cyc): x0 += 1
            taken.update(x0 + W + c for c in cyc); assert x0 + 2*W < end + RG
            for i, c in enumerate(cyc):
                d2 = c - cyc[(i + 1) % len(cyc)]; assert i == 0 or abs(d2) <= mu; go((dirc, d2), 'L', x0 + W + c)
        pos = end + RG; assert pos < n
        for s in range(start, pos, mu + 1):
            for sd in 'LH':
                idx = [i for i in range(s, min(s + mu + 1, pos)) if inp[side(sd, C[i])]]; td = sd if dirc == 'a' else 'LH'[sd == 'L']
                assert idx == [i for i in range(s, min(s + mu + 1, pos)) if out[side(td, C[i])]]
                for i, k in zip(idx, reversed(idx)): assert go((dirc, i - k if sd == 'L' else k - i), sd, i) == (td, k)
    don = {r: [A[r, i] for i in D] for r in 'ab'}; assert min(map(min, don.values())) >= 10 and all(A[s] == 0 for s in A if abs(s[1]) > mu)
    most = max(most, F - min(map(min, don.values()))); assert sum(don['a']) % 2 == sum(don['b']) % 2 == (sum(i*A['a', i] for i in D) + sum(i*A['b', i] for i in D)) % 2 == 0
    # the walk: vertices (u, v); V[u] vertical steps in column u, H[v] horizontal steps in row v
    from collections import defaultdict
    mult = defaultdict(int); V = dict(zip(D, don['a'])); HH = dict(zip(D, don['b'])); cp = {}; rp = {}; t = 0
    for i in D: t += V[i]; cp[i] = t % 2
    t = 0
    for i in D: t += HH[i]; rp[i] = t % 2
    def square(i, j):
        for ed in (('v', i, j), ('v', i + 1, j), ('h', i, j), ('h', i, j + 1)): mult[ed] += 1
    for i in range(-mu, mu):
        if cp[i]: square(i, i); cp[i] = 0; rp[i] ^= 1
        if rp[i]:
            assert i + 1 < mu, "last gap"; square(i + 1, i); rp[i] = 0; cp[i + 1] ^= 1
    for i in range(-mu, mu): mult['h', i, i] += 2; mult['v', i + 1, i] += 2
    mult['v', -mu, -mu] += 2; mult['h', mu - 1, mu] += 2
    for i in D:
        sv = sum(c for (k, x, y), c in mult.items() if k == 'v' and x == i); sh = sum(c for (k, x, y), c in mult.items() if k == 'h' and y == i); assert sv <= 6 and sh <= 6
        assert (V[i] - sv) % 2 == 0 == (HH[i] - sh) % 2
        mult[('v', i, i - 1) if i > -mu else ('v', -mu, -mu)] += V[i] - sv; mult[('h', i, i) if i < mu else ('h', mu - 1, mu)] += HH[i] - sh
    nb = defaultdict(list)
    for (k, x, y), c in mult.items():
        z = (x, y + 1) if k == 'v' else (x + 1, y); nb[x, y].append([(k, x, y), z]); nb[z].append([(k, x, y), (x, y)])
    st = [(0, 0)]; tour = []
    while st:
        v = st[-1]
        while nb[v] and mult[nb[v][-1][0]] == 0: nb[v].pop()
        if nb[v]: ed, z = nb[v][-1]; mult[ed] -= 1; st.append(z)
        else: tour.append(st.pop())
    assert tour[0] == tour[-1] == (0, 0) and len(tour) - 1 == sum(V.values()) + sum(HH.values()) == 2*(n - pos)
    i = j = k = l = pos
    for (u, v), (u2, v2) in zip(tour, tour[1:]):
        assert u == i - k == l - j and v == i - l == k - j
        if v2 == v + 1: assert go(('a', u), 'L', i) == ('L', k); i += 1; k += 1
        elif v2 == v - 1: assert go(('a', u), 'H', j) == ('H', l); j += 1; l += 1
        elif u2 == u + 1: assert go(('b', v), 'L', i) == ('H', l); i += 1; l += 1
        else: assert go(('b', v), 'H', j) == ('L', k); j += 1; k += 1
    assert i == j == k == l == n
assert sum(inp) == sum(out) == 0 and not any(use7.values())
print(f"seed {seed}: W {W}, Q {Q}, nodes put back {nnew}, holes repaired {nh}, far parents {sum(abs(i) > mu for _, i in left)}, donor use in 6.3 {d6}, in 7.2 at most {most}. Every number and length used once.")
