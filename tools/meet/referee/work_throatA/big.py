# big.py: the survival rule and the throat lemma on big lines, own code, graceful sense only.  usage: python3 big.py DOTS LINES
# Start from one edge, put leaves in at random at any gap that leaves the line graceful (tested by lengths, not by the port rule); some lines only at the throat.
import random, sys
n, N = int(sys.argv[1]), int(sys.argv[2]); random.seed(1)
def ok(E, m): return sorted(b - a for a, b in E) == list(range(1, m))
def ins(E, g, w): f = lambda s: s + (s >= g); w = f(w); return [(f(a), f(b)) for a, b in E] + [(min(g, w), max(g, w))]
def out(E, S): f = lambda s: s - sum(q < s for q in S); return [(f(a), f(b)) for a, b in E if a not in S and b not in S]
def leaves(E, m):
    d = [0] * m
    for a, b in E: d[a] += 1; d[b] += 1
    return [s for s in range(1, m) if d[s] == 1]
def par(E, l): return next(a + b - l for a, b in E if l in (a, b))
def options(E, m):    # all (g, w) with a graceful result: the new length is the one missing after the shift
    R = []
    for g in range(1, m + 1):
        L = {b - a + (a < g <= b) for a, b in E}
        if len(L) < m - 1: continue
        d = (set(range(1, m + 1)) - L).pop()
        for w in (g - d, g + d - 1):
            if 0 <= w < m: R.append((g, w))
    return R
sc = bad = th = pairs = spoiled = 0
for t in range(N):
    E, m = [(0, 1)], 2; throaty = t % 2; cut = random.randint(3, n - 1)
    while m < n:
        o = options(E, m)
        if throaty and m > cut or t % 4 == 3: 
            q = [(g, w) for g, w in o if all(a < g <= b for a, b in E)]; o = q or o
        g, w = random.choice(o); F = ins(E, g, w); assert ok(F, m + 1); W = w + (w >= g); lo, hi = min(g, W), max(g, W)
        if m > n - 6:
            lv = leaves(E, m); one = {l for l in lv if ok(out(E, (l,)), m - 1)}; up = lambda l: l + (l >= g); throat = all(a < g <= b for a, b in E)
            for l in lv:
                if l == w: continue
                aft = ok(out(F, (up(l),)), m); z = par(E, l); und = min(l, z) < g <= max(l, z); cov = lo < up(l) < hi
                if l in one: sc += 1; spoiled += not aft; bad += aft != (und != cov)
                else: bad += aft
            if throat:
                th += 1; bad += not all(a < min(g, W) + 1 <= b for a, b in F); bad += not ok(out(F, (g,)), m); bad += w in lv and w not in one
                for p in lv:
                    for q in lv:
                        if p < q and p not in one and q not in one and ok(out(E, (p, q)), m - 2): pairs += 1; bad += w in (p, q) or not ok(out(F, (up(p), up(q))), m - 1)
        E, m = F, m + 1
print(n, 'dots,', N, 'lines: survival cases', sc, 'spoiled', spoiled, 'throat steps', th, 'true pairs', pairs, 'bad', bad)
