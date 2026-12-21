"""Item 4: Younso's two-edge arm example, recounted with own code (glab.cpp enumerates graceful labellings)."""
import subprocess, sys, os, collections, itertools
from functools import lru_cache
GL = sys.argv[1] if len(sys.argv) > 1 else './glab'
def labellings(names, edges):
    idx = {v: i for i, v in enumerate(names)}
    inp = '%d\n' % len(names) + ''.join('%d %d\n' % (idx[a], idx[b]) for a, b in edges)
    out = subprocess.run([GL], input=inp, capture_output=True, text=True).stdout.split('\n')
    res = []
    for l in out:
        if not l: continue
        lab = list(map(int, l.split())); line = [None] * len(names)
        for v, s in zip(names, lab): line[s] = v
        res.append(line)
    return res
def lens(line, edges):
    p = {v: i for i, v in enumerate(line)}; return [abs(p[a] - p[b]) for a, b in edges if a in p and b in p]
def grace(line, edges):
    L = lens(line, edges); return len(L) == len(line) - 1 and sorted(L) == list(range(1, len(line)))
names = ['A', 'B', 'C', 'D', 'u', 'r', 'l1', 'l2', 'l3', 'l4']
EP = [('A', 'B'), ('B', 'C'), ('B', 'D'), ('C', 'u'), ('D', 'r')] + [('A', 'l%d' % i) for i in range(1, 5)]
EX = EP + [('r', 'x')]; ET = EX + [('x', 'y')]
PL = labellings(names, EP)
print('graceful orders of P:', len(PL), '(up to permuting the four A-leaves: %d)' % len({tuple('l' if v[0] == 'l' else v for v in ln) for ln in PL}))
first = [(ln, g) for ln in PL for g in range(11) if grace(ln[:g] + ['x'] + ln[g:], EX)]
print('graceful first insertions of x at r:', len(first))
second = sum(1 for ln, g in first for h in range(12) if grace((ln[:g] + ['x'] + ln[g:])[:h] + ['y'] + (ln[:g] + ['x'] + ln[g:])[h:], ET))
print('graceful second insertions of y at x:', second)
joint = collections.defaultdict(list)
for ln in PL:
    for i, j in itertools.combinations(range(12), 2):          # final slots of the two new dots
        for a, b in (('x', 'y'), ('y', 'x')):
            fin = list(ln); fin.insert(i, a); fin.insert(j, b)
            if grace(fin, ET): joint[abs(i - j) == 1].append(fin)
print('joint insertions, adjacent slots:', len(joint[True]))
sep = joint[False]
orders = {tuple(v for v in f if v not in 'xy') for f in sep}
print('separated joint insertions:', len(sep), '; initial orders admitting one:', len(orders))
# split each into x alone, then y
shapes = collections.Counter(); allB2 = True
for f in sep:
    mid = [v for v in f if v != 'y']; n = len(mid)
    L = sorted(lens(mid, EX)); cnt = collections.Counter(L)
    D = [l for l in cnt if cnt[l] == 2]; M = [l for l in range(1, n) if cnt[l] == 0]
    assert len(D) == 1 and len(M) == 1 and all(c <= 2 for c in cnt.values()); D, M = D[0], M[0]
    up_w1 = (D == M + 1)
    gy = f.index('y'); px = {v: i for i, v in enumerate(mid)}
    sh = sorted(abs(px[a] - px[b]) for a, b in EX if min(px[a], px[b]) < gy <= max(px[a], px[b]))
    e = abs(f.index('y') - f.index('x'))
    want = sorted(l for l in L if l >= e); want.remove(D)     # B2: every bracket >= e minus the band (one D; width 1)
    b2 = (sh == want and e <= M)
    allB2 &= b2 and up_w1
    gx = f.index('x') if f.index('x') < f.index('y') else f.index('x') - 1      # x's gap in P's line
    p0 = [v for v in f if v not in 'xy']; pp = {v: i for i, v in enumerate(p0)}
    shP = sorted(abs(pp[a] - pp[b]) for a, b in EP if min(pp[a], pp[b]) < gx <= max(pp[a], pp[b]))
    ex = abs(f.index('x') - f.index('r'))
    shapes[(D, M, tuple(shP), ex, e, abs(f.index('x') - f.index('y')))] += 1
print('every separated move: up band of width 1 after x, y repairs by B2:', allB2)
for k, c in sorted(shapes.items()): print('  D=%d M=%d shadow of x-gap in P %s x-bracket %d y-bracket %d slots apart %d : %d' % (k + (c,)))
# the target: chains of single peels (T1), and y last-added
def peel_ok(line, edges, first=None):
    E = [e for e in edges]
    @lru_cache(None)
    def red(t):
        ln = list(t)
        if len(ln) <= 2: return True
        for v in ln:
            if first is not None and len(ln) == len(line) and v != first: continue
            deg = [e for e in E if v in e and all(w in t for w in e)]
            if len(deg) != 1: continue
            new = [w for w in ln if w != v]
            if grace(new, E) and red(tuple(new)): return True
        return False
    return red(tuple(line))
names_T = names + ['x', 'y']; TL = labellings(names_T, ET)
canon = lambda ln: tuple('l' if v[0] == 'l' else v for v in ln)
red = [ln for ln in TL if peel_ok(ln, ET)]
redy = [ln for ln in red if peel_ok(ln, ET, first='y')]
print('target: graceful bijections %d (%d up to the A-leaves), reducible to an edge %d (%d), with y peeled first %d'
      % (len(TL), len({canon(l) for l in TL}), len(red), len({canon(l) for l in red}), len(redy)))
# one example per shape, with brackets measured in the line after x alone
seen = set()
for f in sep:
    mid = [v for v in f if v != 'y']; L = sorted(lens(mid, EX))
    xb = abs(mid.index('x') - mid.index('r'))
    p0 = [v for v in f if v not in 'xy']; gx = mid.index('x'); pp = {v: i for i, v in enumerate(p0)}
    shP = tuple(sorted(abs(pp[a] - pp[b]) for a, b in EP if min(pp[a], pp[b]) < gx <= max(pp[a], pp[b])))
    if shP in seen: continue
    seen.add(shP); print('  example: P line', p0, 'x gap', gx, 'shadow', shP, 'x-bracket in P+x', xb, 'final', f)
