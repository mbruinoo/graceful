import sys, subprocess, itertools
from collections import Counter
# Literal checks of Lemmas 1,2,3(parts),4,5 of REPORT.md on every block of a family.
def blocks(m, legs):
    out = subprocess.run(['./tb', str(m), '2'] + [str(x) for x in legs], capture_output=True, text=True).stdout
    for line in out.splitlines():
        if '|' not in line: continue
        parts = [p.strip() for p in line.split('|') if p.strip()]
        yield [list(map(int, p.split(':')[1].split())) for p in parts]

def validate(m, N, legs_paths):
    ranks = [r for p in legs_paths for r in p]
    assert sorted(ranks) == list(range(1, N+1)), "ranks"
    lens = []
    for p in legs_paths:
        prev = None
        for i, r in enumerate(p):
            L = m + r if i == 0 else abs(r - p[i-1])
            if prev is not None: assert L < prev, "not decreasing"
            prev = L; lens.append(L)
    assert sorted(lens) == list(range(m+1, m+N+1)), "lengths"

stats = Counter(); viol = Counter(); examples = {}
def bad(name, info):
    viol[name] += 1
    examples.setdefault(name, info)

def test_block(m, N, paths, ai):
    A = paths[ai]; b = len(A); S = N - b; s = S - m
    col = lambda v: N+1-v
    pos = lambda v: min(v, N+1-v)
    firsts = {p[0] for p in paths}
    others = [p for j,p in enumerate(paths) if j != ai]
    holes = {r for p in others for r in p}
    x = [None] + A                       # x[1..b]
    delta = [None, None] + [N+1-abs(x[i]-x[i-1]) for i in range(2, b+1)]
    # Lemma 1
    stats['L1'] += 1
    if not all(v in firsts for v in range(1, N+1) if col(v) <= m+1): bad('L1a', (paths,))
    if b >= 2:
        for i in range(2, b+1):
            if not (i <= delta[i] <= i+s): bad('L1b', (paths, i))
    if not (col(x[1]) <= S+1): bad('L1c1', (paths,))
    if b >= 2 and N >= 2*S-m+2 and not x[2] < x[1]: bad('L1c2', (paths,))
    # Lemma 2 hypotheses
    if N < 2*S-m+2: return
    k0 = (N-2*s)//3
    if k0 < 1: return
    T = 2*k0+1
    if T > b: return
    stats['L2'] += 1
    ok = True
    for i in range(1, T+1):
        if i % 2 == 1:   # peak positions: x_1 > x_2 < x_3 > ...
            if i+1 <= T and not x[i] > x[i+1]: ok = False
        else:
            if i+1 <= T and not x[i] < x[i+1]: ok = False
    if not ok: bad('L2alt', (paths,)); return
    c = {k: col(x[2*k-1]) for k in range(1, k0+2)}
    r = {k: x[2*k] for k in range(1, k0+1)}
    for k in range(1, k0+1):
        if not (c[k] < c[k+1]): bad('L2c', (paths,))
    for k in range(1, k0):
        if not (r[k] < r[k+1]): bad('L2r', (paths,))
    if max(r.values()) >= min(x[2*k-1] for k in range(1, k0+2)): bad('L2valley', (paths,))
    for k in range(1, k0+1):
        if delta[2*k] != c[k]+r[k]: bad('L2d_even', (paths,))
        if delta[2*k+1] != r[k]+c[k+1]: bad('L2d_odd', (paths,))
        if not (k <= r[k] <= k+s): bad('L2r_bounds', (paths,))
    for k in range(1, k0+2):
        if not (k <= c[k] <= k+s): bad('L2c_bounds', (paths,))
    if not (delta[T] >= T and 3*T >= 2*N-4*s-1): bad('L2deltaT', (paths,))
    # Lemma 3
    walls = set(x[1:T+1])
    nonwall = [v for v in range(1, N+1) if v not in walls]
    Adepths = set(delta[2:b+1])
    unused = [d for d in range(2, delta[T]+1) if d not in Adepths]
    # expected: lead depths + sigma of interior nonwall
    lead = list(range(2, delta[2]))
    sigma = {}   # key ('c',p) or ('r',h) -> depth
    for k in range(1, k0+1):
        for p in range(c[k]+1, c[k+1]):
            sigma[('c', p)] = r[k] + p
    for k in range(1, k0):
        for h in range(r[k]+1, r[k+1]):
            sigma[('r', h)] = h + c[k+1]
    exp = sorted(lead + list(sigma.values()))
    if exp != unused: bad('L3set', (paths, exp, unused))
    for (t, y), d in sigma.items():
        if not d <= 2*y+s: bad('L3sigma', (paths, t, y))
        v = N+1-y if t == 'c' else y
        if v in walls: bad('L3nonwall', (paths,))
    prestart = [('c', p) for p in range(1, c[1])] + [('r', h) for h in range(1, r[1])]
    if len(prestart) != len(lead): bad('L3lead', (paths,))
    # Lemma 4 / 5
    def nX(X): return sum(1 for v in nonwall if pos(v) <= X)
    def holesLE(Y): return sum(1 for v in holes if pos(v) <= Y)
    for X in range(max(c[1], r[1]), N):
        if delta[T] >= 2*X+s+1:
            stats['L4'] += 1
            if nX(X) > s: bad('L4n', (paths, X))
            # every nonwall position <= X is prestart or interior with sigma<=2X+s
            posset = []
            for v in nonwall:
                if v <= X: posset.append(('r', v))
                if N+1-v <= X: posset.append(('c', N+1-v))
            for q in posset:
                if q in prestart: continue
                if q in sigma and sigma[q] <= 2*X+s: continue
                bad('L4class', (paths, X, q))
        X0 = max(c[1], r[1], m+1)
        if X >= X0:
            D = 2*X+s; Y = D+m
            if delta[T] >= D+1:
                stats['L5'] += 1
                if holesLE(Y) < nX(X)+m: bad('L5holes', (paths, X))
                inXY = sum(1 for v in nonwall if X < pos(v) <= Y)
                if inXY < m: bad('L5nonwall_in_annulus', (paths, X))
                hXY = sum(1 for v in holes if X < pos(v) <= Y)
                if hXY < m: bad('L5holes_in_annulus', (paths, X))
                if holesLE(Y) == nX(X)+m: stats['L5_sharp'] += 1
                # slots: depths in [2,D] not used by A
                slots = [d for d in range(2, D+1) if d not in Adepths]
                if len(slots) < nX(X): bad('L5slots_lb', (paths, X))
                # (ii)-(iii): slots <= holes(<=Y) - m
                if len(slots) > holesLE(Y) - m: bad('L5slots_ub', (paths, X))
    # n(X0) >= m+e
    X0 = max(c[1], r[1], m+1); e = X0-(m+1)
    stats['n0'] += 1
    if nX(X0) < m+e: bad('n0', (paths, X0))
    if e > max(0, s-m): bad('e_range', (paths,))
    if c[1]+r[1] != delta[2] or delta[2] > s+2: bad('start', (paths,))

def run(m, shorts, bs):
    for b in bs:
        legs = list(shorts) + [b]
        N = sum(legs)
        cnt = 0
        for bl in blocks(m, legs):
            cnt += 1
            validate(m, N, bl)
            ais = [j for j, p in enumerate(bl) if len(p) == b]
            for ai in ais:
                test_block(m, N, bl, ai)
        print(f"m={m} legs={legs} N={N} blocks={cnt}", flush=True)

if __name__ == '__main__':
    m = int(sys.argv[1]); lo, hi = int(sys.argv[2]), int(sys.argv[3]); shorts = list(map(int, sys.argv[4:]))
    run(m, shorts, range(lo, hi+1))
    print("stats", dict(stats)); print("violations", dict(viol))
    for k, v in examples.items(): print("EX", k, v)
