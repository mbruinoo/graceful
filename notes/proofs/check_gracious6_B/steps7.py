"""Checks the written proof of half (B) for k = 7 (section 5) step by step with plain search, on the short list only.
usage: steps7.py short_k7.jsonl"""
import sys, itertools
from cert import read, parse, canon, edges
from trees import *
from shortlist7 import L, A, B, C, S, T, P3
lines = read(sys.argv[1])
F, F7 = Finder(lines), Finder([d for d in lines if sum(edges(b) for _, f, _ in d['cuts'] for b in parse(f)) == 7])
L, A, B, C, S, T, P3 = (canon(parse(s)[0]) for s in (L, A, B, C, S, T, P3))
small = [t for n in range(1, 7) for t in rooted(n)]
two = [t for t in small if edges(t) >= 2]
bad = 0


def piece(e, g, other, fd=F7):
    """end e at u, end g at w, joined by a path of 2 edges (same colour) or 3, rooted at an inner node of the path"""
    u, w = tuple(e), tuple(g)
    return fd.find(adj_of((u, (w,)) if other else (u, w)), down=True) is not None


def step(name, ok, n):
    global bad
    bad += not ok
    print(('ok    ' if ok else 'WRONG ') + f'k = 7, {name} ({n} cases)')


def allowed(X, Y, other):
    """the pairs that Lemma 6 leaves"""
    a, b = sorted((X, Y), key=edges)
    return edges(b) <= 3 or (b == S or edges(b) == 4) and a == A or (a, b) == (B, C) or a == b == T and not other


ok, n = True, 0
for X, Y in itertools.combinations_with_replacement(two, 2):
    for o in (0, 1):
        n += 1
        ok &= allowed(X, Y, o) or piece([X], [Y], o)
step('Lemma 6, two nodes', ok, n)
ok, n = True, 0
for X, Y in itertools.combinations_with_replacement(two, 2):
    n += 1
    ok &= allowed(X, Y, 0) or F7.find(adj_of((X, Y)), down=True) is not None
step('Lemma 6, both at one node', ok, n)
ok = all(piece([X, Y], [Z], o) for X in rooted(3) for Y in rooted(3) for Z in small for o in (0, 1)) and \
    all(piece([A] * 3, [Z], o) for Z in small for o in (0, 1))
step('Lemma 7: two 3-edge branches, or three A, against any leaf', ok, 10 * len(small))


def nosum7(l):
    s = {0}
    for b in l:
        s |= {x + b for x in s}
    return 7 not in s


lists = [(a, b, c) for a in range(8) for b in range(3) for c in range(2)]
step('at most two A, at most one 3-edge branch, and L: total 7 or more contains exactly 7',
     not any(nosum7([1] * a + [2] * b + [3] * c) and a + 2 * b + 3 * c >= 7 for a, b, c in lists), len(lists))
step('a stars T against b stars T, same colour, 2 to 6 each', all(piece([T] * a, [T] * b, 0, F) for a in range(2, 7) for b in range(2, 7)), 25)
cnt, ok = 0, True


def centre(i, cur, tot):
    global cnt, ok
    if tot >= 7:
        cnt += 1
        if F.find(adj_of(tuple(cur))) is None:
            ok = False
            print('no piece', cur)
    for j in range(i, len(small)):
        if tot + edges(small[j]) <= 11:
            centre(j, cur + [small[j]], tot + edges(small[j]))


centre(0, [], 0)
for l in [(C, B) + (A,) * a + (L,) * b for a in range(4) for b in range(4)] + [(T,) * a for a in range(2, 10)] + [(S,) + (A,) * a for a in range(1, 7)]:
    cnt += 1
    ok &= F.find(adj_of(l)) is not None
step('Lemma 8: one centre, every list of small branches to 11 edges, and longer lists of stars', ok, cnt)
sys.exit(bool(bad))
