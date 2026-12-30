"""Writes the short list for k = 7 (short_k7.jsonl) that the written proof uses (section 5).  usage: shortlist7.py CERT > short_k7.jsonl
1. the sets of branches with 7 edges at one node, all but two (113);  2. the 117 pairs with 7 edges at two nodes named in facts G1 to G4;
3. six larger pieces made of stars.  1 and 2 are solved here, 3 is copied from CERT, but for the last (stars.py); cert.py checks all of it."""
import sys, json, itertools
from cert import read, parse
from trees import rooted
from two6 import solve1
from stars import piece
from shortlist import norm, show
L, A, B, C, S, T = ('(' + '()' * i + ')' for i in range(6))
P3 = '((()))'
one = lambda n: ['(' + show(t) + ')' for t in rooted(n)]              # single branches with n edges
G1 = [(L, x, c) for x in one(6) + [A * 3, P3 + P3, P3 + B, B + B] for c in (0, 1) if (x, c) != (T, 1)]
G2 = [(A, x, c) for x in one(5) + [L * 5] for c in (0, 1) if x != S] + [(L + L, x, c) for x in one(5) for c in (0, 1)]
G3 = [(z, x, c) for x in one(4) for z in (P3, B, L + A, L * 3) for c in (0, 1) if (z, x) != (B, C)]
G4 = [(z, L * 4, c) for z in (P3, B) for c in (0, 1)]
BIG = [[(0, T * 7, 0)]] + [[(0, T * i, 1), (1, L * i, i == 5)] for i in (2, 3, 4, 5)]


def line(cuts):
    lab = {}
    for t in itertools.product(range(7), repeat=len(cuts) - 1):
        r = solve1([(c, x, parse(f)) for (c, f), x in zip(cuts, (0,) + t)], 7)
        if r is None:
            return None
        lab[','.join(map(str, t))] = r
    return {'k': 7, 'cuts': [[c, f, 0] for c, f in cuts], 'lab': lab, 'repair': {}}


if __name__ == '__main__':
    out = [line([(0, show(f))]) for f in rooted(8)]
    print('one node, no labelling:', [show(f) for f, d in zip(rooted(8), out) if d is None], file=sys.stderr)
    out = [d for d in out if d]
    print(len(out), 'one-node pieces;', *map(len, (G1, G2, G3, G4)), 'pairs', file=sys.stderr)
    for f, g, c in G1 + G2 + G3 + G4:
        out.append(line([(0, f), (c, g)]))
        assert out[-1], (f, g, c)
    theirs = {}
    for d in read(sys.argv[1]):
        theirs.setdefault(norm(d['cuts']), d)
    for cuts in BIG:
        out.append(theirs[norm(cuts)])
    out.append(piece(7, 6, next(iter(out[-5]['lab'].values()))))          # six stars | one star: difference 0 is seven stars at one node
    for d in out:
        if not d['repair']:
            d = {**d, 'cuts': [[c, f, 0] for c, f, _ in d['cuts']]}
        print(json.dumps(d, separators=(',', ':')))
