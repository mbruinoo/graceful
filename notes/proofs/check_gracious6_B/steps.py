"""Checks the written proof of half (B) (section 4) step by step with plain search, on the short list only.
usage: steps.py short_k6.jsonl"""
import sys, itertools, random
from cert import read, parse, canon, edges
from trees import *
from shortlist import S, A, B, L, P3, P4, C
lines = read(sys.argv[1])
F, F6 = Finder(lines), Finder([d for d in lines if sum(edges(b) for _, f, _ in d['cuts'] for b in parse(f)) == 6])
one = lambda s: canon(parse(s)[0])
S, A, B, L, P3, P4, C = map(one, (S, A, B, L, P3, P4, C))
small = [t for n in range(1, 6) for t in rooted(n)]
two = [t for t in small if edges(t) >= 2]


def ends(e, g, diff):
    """end e at u, end g at w, joined by a path of 2 edges (same colour) or 3; rooted at an inner node of the path"""
    u, w = tuple(e), tuple(g)
    return adj_of((u, (w,)) if diff else (u, w))


def piece(e, g, diff, fd=F6):
    return fd.find(ends(e, g, diff), down=True) is not None


def nosum6(l):
    s = {0}
    for b in l:
        s |= {x + edges(b) for x in s}
    return 6 not in s


bad = 0


def step(name, ok, n):
    global bad
    bad += not ok
    print(('ok    ' if ok else 'WRONG ') + f'{name} ({n} cases)')


# Lemma 1: X with 4 or 5 edges, any Y with at least 2
left = [(X, Y, d) for X in two if edges(X) >= 4 for Y in two for d in (0, 1) if not piece([X], [Y], d)]
step('Lemma 1: X in {S, C, P4}', {X for X, _, _ in left} <= {S, C, P4}, 2 * 13 * len(two))
# Lemma 2: X = C or P4
step('Lemma 2: then Y = A, other colour', all(Y == A and d for X, Y, d in left if X != S), 4 * len(two))
# Lemma 3: X = P3
step('Lemma 3: P3 with S, B same, P3 other', piece([P3], [S], 0) and piece([P3], [S], 1) and piece([P3], [B], 0) and piece([P3], [P3], 1), 4)
# the same with X and Y at one node
n = 0
ok = True
for X, Y in itertools.product(two, two):
    if edges(X) in (4, 5) and edges(X) + edges(Y) != 6:
        n += 1
        have = F6.find(adj_of((X, Y)), down=True) is not None
        ok &= have or X == S
step('Lemmas 1, 2 with X and Y at the same node', ok, n)
# the lists of small branches
V = [L, A, P3, B, S]
E = [l for s in range(0, 8) for r in range(0, 7) for l0 in itertools.combinations_with_replacement(V[:4], r) for l in [l0 + (S,) * s]
     if nosum6(l) and sum(map(edges, l)) >= 7]
noS = [l for l in E if S not in l]
step('lists without S are 3+A+A', sorted(noS) == sorted([(A, A, P3), (A, A, B)]), len(noS))
step('lists with S: at most one branch of 3 edges, at most two A, no L', all(l.count(A) < 3 and l.count(P3) + l.count(B) < 2 and L not in l for l in E if S in l), len(E))
cnt = 0
ok = True
for e, g in itertools.combinations_with_replacement(E, 2):
    for d in (0, 1):
        cnt += 1
        if P3 in e + g or d:
            r = piece(e, g, d)
        else:
            r = piece(e, g, d, F)
        if not r:
            ok = False
            print('no piece', e, g, d)
step('Lemma 4: any two ends from L, A, P3, B, S (up to 7 S); with P3 or other colours the 6-edge pieces are enough', ok, cnt)
# one centre: all lists of small branches, pieces in every direction
cnt = 0
ok = True


def centre(i, cur, lim):
    global cnt, ok
    if sum(map(edges, cur)) >= 6:
        cnt += 1
        if F.find(adj_of(tuple(cur))) is None:
            ok = False
            print('no piece', cur)
    for j in range(i, len(small)):
        if sum(map(edges, cur)) + edges(small[j]) <= lim:
            centre(j, cur + [small[j]], lim)


centre(0, [], 11)
for e in E:
    cnt += 1
    if F.find(adj_of(e)) is None:
        ok = False
        print('no piece', e)
step('Lemma 5: one centre, every list of small branches to 11 edges, and the lists above', ok, cnt)
sys.exit(bool(bad))
