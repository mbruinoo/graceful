# Exhaustive checks of the lemmas in this directory, every tree placement on n <= N vertices.
#  IC  insertion catalogue: brute force (every new point position, every neighbour) vs the catalogue rule.
#  END the two end insertions are always in the catalogue.
#  CH  every gap usable  <=>  brackets form a nested chain; count = 2^(m-1); all such trees are caterpillars,
#      and every caterpillar on n vertices has one.
#  AL  a gap with r = 1 is usable  <=>  the placement is an alpha-labelling (some k: every edge has one end <= k < other).
#  ST  stability: after inserting Y (new bracket length s), a removable leaf v (bracket r) stays removable
#      iff  (Y's new bracket passes strictly over v)  ==  (r < s).
#  GP  gap persistence: a usable gap g (crossing {r..m}) is still usable after Y iff not (s<r and Y crosses g)
#      and not (s>r and Y does not cross g).
#  RC  receivers: 0, m and every neighbour of a removable leaf receive a leaf by some catalogue insertion.
import sys
from corona import placements
from scan2 import is_cat, canon
import networkx as nx
def lens_ok(b): return sorted(hi - lo for lo, hi in b) == list(range(1, len(b) + 1))
def edges(a): return [(a[d-1], a[d-1] + d) for d in range(1, len(a) + 1)]
def catalogue(a):
    m = len(a); out = []
    for g in range(0, m + 2):
        cross = [d for d in range(1, m + 1) if a[d-1] <= g - 1 < g <= a[d-1] + d]
        r = m + 1 - len(cross)
        if cross and min(cross) != r: continue
        for t in (g - r, g + r - 1):
            if 0 <= t <= m: out.append((g, t, r))
    return out
def insert(a, g, t):
    sh = lambda x: x + 1 if x >= g else x
    E = [(sh(lo), sh(hi)) for lo, hi in edges(a)] + [tuple(sorted((g, sh(t))))]
    return E
def to_a(E):
    m = len(E); b = [None] * m
    for lo, hi in E: b[hi - lo - 1] = lo
    return tuple(b)
def removable(a):
    m = len(a); E = edges(a); deg = [0] * (m + 1)
    for lo, hi in E: deg[lo] += 1; deg[hi] += 1
    R = {}
    for d in range(1, m + 1):
        for v in (a[d-1], a[d-1] + d):
            if deg[v] == 1 and all(((a[f-1] < v < a[f-1] + f) == (f > d)) for f in range(1, m + 1) if f != d):
                R[v] = (a[d-1] + a[d-1] + d - v, d)   # parent, length
    return R
N = int(sys.argv[1]); N0 = int(sys.argv[2]) if len(sys.argv) > 2 else 3
for n in range(N0, N + 1):
    m = n - 1; bad = dict(IC=0, END=0, CH=0, AL=0, ST=0, GP=0, RC=0); nst = ngp = 0; chains = 0; catshapes = set()
    for a in placements(n):
        cat = set((g, t) for g, t, r in catalogue(a))
        # IC brute force
        for g in range(0, m + 2):
            for t in range(0, m + 1):
                ok = lens_ok(insert(a, g, t))
                if ok != ((g, t) in cat): bad['IC'] += 1
        if (0, m) not in cat or (m + 1, 0) not in cat: bad['END'] += 1
        # CH
        allgaps = all(any(gg == g for gg, t in cat) for g in range(0, m + 2))
        nested = all(a[d] <= a[d-1] and a[d] + d + 1 >= a[d-1] + d for d in range(1, m))
        if allgaps != nested: bad['CH'] += 1
        if nested:
            chains += 1; G = nx.Graph(edges(a)); catshapes.add(canon(G))
            if not is_cat(G): bad['CH'] += 1
        # AL
        r1 = any(r == 1 for g, t, r in catalogue(a))
        alpha = any(all(lo <= k < hi for lo, hi in edges(a)) for k in range(0, m))
        if r1 != alpha: bad['AL'] += 1
        R = removable(a)
        # RC
        recv = set(t for g, t, r in catalogue(a))
        need = {0, m} | {p for v, (p, d) in R.items()}
        if not need <= recv: bad['RC'] += 1
        # ST, GP
        usable = {}
        for g, t, r in catalogue(a): usable[g] = r
        for g, t, s in catalogue(a):
            b = to_a(insert(a, g, t)); R2 = removable(b); sh = lambda x: x + 1 if x >= g else x
            lo, hi = sorted((g, sh(t)))
            for v, (p, r) in R.items():
                if v == t: continue          # v gets a neighbour: no longer a leaf
                nst += 1
                pred = (lo < sh(v) < hi) == (r < s)
                if pred != (sh(v) in R2): bad['ST'] += 1
            U2 = set(gg for gg, tt, rr in catalogue(b))
            for h, r in usable.items():
                if h == g: continue          # the same gap is split in two; skip
                h2 = h + 1 if h > g else h   # image of gap h (between h-1 and h)
                ngp += 1
                crosses = lo <= h2 - 1 < h2 <= hi
                pred = not ((s < r and crosses) or (s > r and not crosses))
                if pred != (h2 in U2): bad['GP'] += 1
    ncat = sum(1 for G in nx.nonisomorphic_trees(n) if is_cat(G))
    print(f'n={n}: nested chains {chains} (2^(m-1) = {2**(m-2) if m>=2 else 1}*2 = {2**(m-1)}), caterpillar shapes from chains {len(catshapes)} of {ncat} caterpillars; '
          f'ST cases {nst}, GP cases {ngp}; failures {bad}')
    sys.stdout.flush()
