"""Two long thin even branches at one top node, so that the tag of Lemma 2 (m, with w and w* and many leaves) meets every
place of a path it can meet. w is a deepest node that is no leaf, so at most two levels hang below m in its piece: m can be
at the places 12, 13, 14 of a path, or in a short forest, never at a head (place 8) or on the stem. That is the sentence R1
of theoremOP_fresh.md; without it the count of section 2.7 would miss the leaves of a tag at a head."""
import random, sys
from collections import Counter
from build import Build
def spine(ch, at, n, rng, fat, side):
    """n spine nodes, each with one more kid; the last one is w"""
    def new(a): k = len(ch); ch[k] = []; ch[a].append(k); return k
    a = new(at)
    for i in range(n-1):
        b, c = new(a), new(a)
        if i == n-2:
            [new(c) for _ in range(2*rng.randrange(fat+1))]
            for _ in range(rng.choice([0, 0, 2])):
                d = new(a); [new(d) for _ in range(2*rng.randrange(3)*(fat > 0))]
        elif i < n-16 and rng.random() < side: [new(c) for _ in range(2)]
        elif i < n-40 and rng.random() < side/2: [spine(ch, c, rng.randrange(13, n-i-4), rng, 0, 0) for _ in 'ab']
        a = b
    for _ in range(2+2*rng.randrange(fat+1)): new(a)
lo, hi, DE, FE = map(int, sys.argv[1:5]); st, place = Counter(), Counter()
for t in range(lo, hi):
    rng = random.Random(t); ch = {0: [1], 1: [2], 2: []}
    spine(ch, 1, 24+t % 97, rng, rng.choice([0, 0, 1, 40]), rng.choice([0, .1, .5])); spine(ch, 1, rng.randrange(3, 140), rng, rng.choice([0, 3]), .5)
    k = len(ch); ch[k] = []; ch[2].append(k); ch[k+1] = []; ch[2].append(k+1)
    s = len(ch); N = 2**261*s+t if (DE, FE) == (46, 226) else 10**10*2**FE*s+t
    B = Build(ch, 0, [0, 1, 2], N, DE, N//10**10, rng, rng.random() < .3, FE != 226); B.topset = {1, k, k+1}; B.run(); st += B.st
    E = B.E
    for m, T in E.tags.items():
        assert m not in E.stem
        for i, (a, q) in enumerate(E.paths):
            if m in q:
                place['path %d' % (q.index(m)+1)] += 1
                assert q.index(m) >= 11
        if m not in E.marked: place['forest'] += 1
print(f'F 2^{FE}s:', hi-lo, 'trees;', {k: st[k] for k in st if 'tag' in k or k == 'paths'}); print('   places of m:', dict(sorted(place.items())))
