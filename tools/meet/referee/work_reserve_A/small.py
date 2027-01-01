"""(a) offers for pairs: chances by full enumeration; (b) signs and parity of step 2 on real rows; (c) Lemma P's joint chances on small laws."""
import itertools, random
from fractions import Fraction as F
from math import isqrt
rnd = random.Random(2)
# (a) integers 0..n-1 as numbers; pairs (a,a+gap); packets = disjoint blocks of integers. Loads p are squares times p0, so chances are rational.
for trial in range(60):
    n = 5; gap = rnd.choice((1, 2)); th = F(1, rnd.choice((4, 6))); blk = [rnd.randrange(3) for _ in range(n)]   # packet 2 = none
    idle = lambda S: (1-th)**len({blk[i] for i in S if blk[i] < 2})
    r = {a: F(rnd.randint(1, 3), 12) for a in range(n-gap)}                 # offer of each end
    pair = {a: r[a]**2*idle((a, a+gap)) for a in r}                         # the load this stands for
    num = {i: F(rnd.randint(1, 3), 12)*idle((i,)) for i in range(n)}
    opts = []
    for i in range(n):
        o = [('n', num[i]/idle((i,)))]
        if i in r: o.append(('a', r[i]))
        if i-gap in r: o.append(('b', r[i-gap]))
        o.append(('-', 1-sum(x[1] for x in o))); assert o[-1][1] >= 0; opts.append(o)
    cp = dict.fromkeys(pair, F(0)); cn = dict.fromkeys(num, F(0)); joint = {}
    for act in itertools.product((0, 1), repeat=2):
        pa = F(1)
        for z in act: pa *= th if z else 1-th
        for ch in itertools.product(*opts):
            pr = pa
            for x in ch: pr *= x[1]
            if not pr: continue
            f = lambda i: not (blk[i] < 2 and act[blk[i]])
            A = [a for a in pair if ch[a][0] == 'a' and ch[a+gap][0] == 'b' and f(a) and f(a+gap)]
            N = [i for i in num if ch[i][0] == 'n' and f(i)]
            u = [z for a in A for z in (a, a+gap)]+N; assert len(u) == len(set(u))
            for a in A: cp[a] += pr
            for i in N: cn[i] += pr
            for a in A:
                for i in N: joint[a, i] = joint.get((a, i), 0)+pr
                for b in A:
                    if a < b: joint['p', a, b] = joint.get(('p', a, b), 0)+pr
    assert cp == pair and cn == num
    for a in pair:
        for i in num:
            if i not in (a, a+gap): assert joint[a, i] >= pair[a]*num[i]
        for b in pair:
            if a < b and not {a, a+gap} & {b, b+gap}: assert joint['p', a, b] >= pair[a]*pair[b]
print('pairs: chance = load in 60 systems, no number twice, joint chances at least the product')
# (b) step 2
M = 10**6; g = 499*M//1000-M//2
if g % 2 == 0: gs = (g, g-1)
else: gs = (g, g-1)
most = 0
for trial in range(4000):
    leaf = trial % 2; gg = gs[trial//2 % 2]; n = rnd.randint(1, 6)
    if leaf:
        num = [[rnd.randint(1, M) for _ in range(2)] for _ in range(n)]; L = [[rnd.randint(1, 48*M//100) for _ in range(n)]]
        dem = [sum(x-a for a, x in num)]; par = sum(map(sum, num))
    else:
        a = [rnd.randint(46*M//100, 54*M//100) for _ in range(n)]; num = [(z, rnd.randint(3*M//100, 97*M//100), rnd.randint(3*M//100, 97*M//100), z+gg) for z in a]
        L = [[rnd.randint(1, 48*M//100) for _ in range(n)] for _ in range(3)]
        dem = [sum(r[i+1]-r[i] for r in num) for i in range(3)]; par = sum(r[0]+r[3] for r in num)
    if (sum(map(sum, L))-par) % 2: L[0][0] += 1 if L[0][0] < 48*M//100 else -1
    E = [sum(l)-d for l, d in zip(L, dem)]; assert sum(E) % 2 == 0
    odd = [i for i, e in enumerate(E) if e % 2]; assert len(odd) in (0, 2); opened = 0
    if odd:
        third = ({0, 1, 2}-set(odd)).pop(); l = rnd.randint(2*M//100, 3*M//100-1); l += (l-gg) % 2 == 0
        o1 = rnd.randint(-M//10, M//10); o2 = gg-l-o1; assert (o1-o2) % 2
        E[odd[0]] += o2-o1; E[odd[1]] += o1-o2; opened += 1
    for c, e in enumerate(E):
        assert e % 2 == 0; w = e//2; pcs = 0
        while w:
            v = max(-M//100, min(M//100, w)); r = rnd.randint(2*M//100, 3*M//100); q = v-r
            assert q < 0 < r and abs(q) != r and M//100 <= -q <= 4*M//100 and gg not in (r, q, -r, -q)
            e -= 2*v; w -= v; pcs += 1
        assert e == 0 and pcs <= 75*n+2; most = max(most, pcs/n); opened += 2*pcs
print('signs: 4000 random terminal sets, both parities of g; pieces per column and row at most', round(most, 1), '(text 75)')
# (c) Lemma P: one shift common, own shifts, arbitrary joint z, new numbers; final numbers of 4 nodes; all joint events of the table
worst = 0
for trial in range(40):
    H = 8; R = rnd.randint(2, 4); z = [rnd.randrange(H) for _ in range(4)] if trial % 2 else [5, 2, 5, 2]
    e0 = rnd.randint(0, R); legal = rnd.sample(range(H), 4)
    law = {}
    at = []
    for v in range(4):                                # given z, e0: own shift; change if out of range (or by a coin), new number uniform in legal
        d = {}
        for s in range(R+1):
            x = z[v]+s-e0
            if 0 <= x < H: d[x] = d.get(x, 0)+F(3, 4)/(R+1); rest = F(1, 4)
            else: rest = F(1)
            for y in legal: d[y] = d.get(y, 0)+rest/(R+1)/4
        at.append(d)
    om = F(R+1, H); B = max(1/om, F(H, 4))             # atoms at most B/H each way; beta = 2B
    be = 2*B
    P = lambda *ev: sum(at[0].get(a, 0)*at[1].get(b, 0)*at[2].get(c, 0)*at[3].get(d, 0) for a in range(H) for b in range(H) for c in range(H) for d in range(H) if all(f(a, b, c, d) for f in ev))
    for k1 in range(0, H, 3):
        for k2 in range(1, H, 2):
            tab = [(P(lambda a,b,c,d: a == k1, lambda a,b,c,d: b == k2), be**2/H**2),
                   (P(lambda a,b,c,d: a == k1, lambda a,b,c,d: abs(a-b) == k2), 2*be**2/H**2),
                   (P(lambda a,b,c,d: a == k1, lambda a,b,c,d: abs(c-b) == k2), 2*be**3/H**2),
                   (P(lambda a,b,c,d: abs(a-b) == k2, lambda a,b,c,d: abs(c-b) == k1+1), 4*be**3/H**2),
                   (P(lambda a,b,c,d: abs(a-b) == k2, lambda a,b,c,d: abs(c-d) == k1+1), 4*be**4/H**2)]
            for p, q in tab: assert p <= q; worst = max(worst, p/q)
print('Lemma P: the five lines of the table hold on 40 small laws, at most', round(float(worst), 3), 'of the bound')
