"""Reads the labellings written by `check base n n file` and does size n again from the definitions; shares no code with it.
Every labelling is tested; every allowed demand (written here from the shapes C, D, E of the text) must be met by one of them,
turned inside out or not; no excluded demand may be met. Lines: word, then places of the spine nodes, then of the leaves."""
import sys, itertools, collections
n = int(sys.argv[2]); byword = collections.defaultdict(list); count = 0
for line in open(sys.argv[1]):
    w, *pl = line.split(); byword[w].append(tuple(map(int, pl)))
def words(n):
    out = set()
    for L in range((n + 1) // 2, n):
        zeros = 2 * L - n
        for par in (0, 1):
            inner = [i for i in range(1, L - 1) if i % 2 == par]
            for ends in itertools.product('01', repeat=2):
                k = zeros - ends.count('0')
                if k < 0: continue
                for c in itertools.combinations(inner, k):
                    s = ['1'] * L; s[0], s[-1] = ends
                    for i in c: s[i] = '0'
                    s = ''.join(s)
                    if '00' not in s: out.add(min(s, s[::-1]))
    return out
def excluded(w, kind, i, t, size, sizes, left, right):   # demand = (wish, parity) or None
    L = len(w)
    if t == size - 1:                                    # inside out
        t = 0
        flip = lambda d, m: d and (1 - d[0], (m - 1 - d[1]) % 2)
        left, right = flip(left, sizes[0]), flip(right, sizes[(L - 1) % 2])
    if i > L - 1 - i: w, i, left, right = w[::-1], L - 1 - i, right, left   # v near the left end
    inner0 = [k for k in range(1, L - 1) if w[k] == '0']
    known = {}
    if kind == 's': known[i] = t % 2
    if left: known[0] = left[1]
    if right: known[L - 1] = right[1]
    if kind == 'l' and t == 0:
        if i == 0: known[0] = 0                          # D, E: the neighbour is on place 0
        if i == 0 and inner0 == [1]: known[1] = 1        # E
        if i == 1 and inner0 == [2] and (left[0] == 0 or left[1] == 0): known[2] = 1   # C
    two = inner0 + [k for k in (0, L - 1) if w[k] == '1']
    if any(k not in known for k in two): return False
    return (sum(known[k] for k in two) - (sizes[0] - 1) * (sizes[1] - 1)) % 2 == 1
W = words(n); assert set(min(w, w[::-1]) for w in byword) == W, "words"
dem = exc = bad = 0
for w in W:
    if w not in byword: w = w[::-1]
    L = len(w); nodes = [('s', i) for i in range(L)] + [('l', i) for i in range(L) if w[i] == '1']
    side = [i % 2 if k == 's' else 1 - i % 2 for k, i in nodes]; sizes = [side.count(0), side.count(1)]
    at = {x: j for j, x in enumerate(nodes)}
    edges = [(i, i + 1) for i in range(L - 1)] + [(i, at['l', i]) for i in range(L) if w[i] == '1']
    have = collections.defaultdict(set)
    for pl in byword[w]:
        count += 1
        assert len(pl) == n and sorted(p for p, s in zip(pl, side) if s == 0) == list(range(sizes[0])) and sorted(p for p, s in zip(pl, side) if s) == list(range(sizes[1]))
        assert sorted(pl[a] + pl[b] for a, b in edges) == list(range(n - 1))
        for q in (pl, tuple(sizes[s] - 1 - p for p, s in zip(pl, side))):
            for j in range(n): have[j, q[j]].add((q[0], q[L - 1]))
    mb = sizes[(L - 1) % 2]; ok = lambda d, p, m: d is None or (p % 2 == d[1] and (p >= 5 if d[0] == 0 else p < m - 5))
    D = list(itertools.product((0, 1), (0, 1)))
    for j, (k, i) in enumerate(nodes):
        for t in range(sizes[side[j]]):
            pts = have[j, t]
            for l in (D if i > 0 else [None]):
                part = [p for p in pts if ok(l, p[0], sizes[0])]
                for r in (D if i < L - 1 else [None]):
                    m = any(ok(r, p[1], mb) for p in part)
                    if excluded(w, k, i, t, sizes[side[j]], sizes, l, r):
                        exc += 1; assert not m, "excluded demand met"
                    else:
                        dem += 1; bad += not m
print(f"n={n}: {len(W)} words, {count} labellings right, {dem} allowed demands, {bad} not met, {exc} excluded, none of them met")
