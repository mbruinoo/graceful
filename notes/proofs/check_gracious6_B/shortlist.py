"""Writes the short list (short_k6.jsonl) that the written proof uses.   usage: shortlist.py CERT > short_k6.jsonl
1. every set of branches with 6 edges at one node (48);  2. the 47 pairs of branch sets, 6 edges at two nodes, of section 4 (facts F1 to F4);
3. fourteen larger pieces.  1 and 2 are solved here; 3 is copied from CERT.  cert.py checks the result, wherever it came from.
shortlist.py CERT pairs: prints which of the 96 pairs with 6 edges have no labelling for some difference (nothing in the proof needs this)"""
import sys, json, itertools
from cert import read, parse, canon
from trees import rooted
from two6 import solve
S, B, A, L = '(()()()())', '(()())', '(())', '()'
BIG = [[(0, S + S + A, 0)], [(0, S + B + A + A, 0)], [(0, S * 6, 0)],
       [(0, S + S, 1), (1, L * 2, 0)], [(0, S + S, 0), (1, L * 2, 1)], [(0, S * 3, 1), (1, L * 3, 0)], [(0, S * 4, 1), (1, L * 4, 1)],
       [(0, S * 5, 1), (0, S, 0)], [(0, S + A, 1), (0, S, 0)], [(0, S + A + A, 0), (1, L * 3, 0)], [(0, S + B, 1), (1, L * 4, 0)],
       [(0, B + A + A, 0), (0, B + A, 0)], [(0, S + A, 0), (0, B + A, 0)], [(0, S + B, 0), (0, A + A, 0)]]

P3, P4, C = '((()))', '(((())))', '(()()())'
FOUR = [P4, '((()()))', '(()(()))', C, P3 + L, B + L, A + A, A + L + L, L * 4]
FIVE = ['((((()))))', '(((()())))', '((()(())))', '((()()()))', '(()((())))', '(()()(()))']
PAIRS = [(L, x, c) for x in FIVE for c in (0, 1)] + [(L, '((())(()))', 0)]                                       # F1
PAIRS += [(A, x, c) for x in FOUR for c in (0, 1) if (x, c) not in ((P4, 1), (C, 1), (L * 4, 1), (A + A, 0))]        # F2
PAIRS += [(L + L, x, c) for x in FOUR for c in (0, 1) if (x, c) not in ((A + A, 1), (L * 4, 0))]                    # F3
PAIRS += [(P3, L * 3, 0), (P3, L * 3, 1), (P3, P3, 1), (P3, B, 0)]                                                # F4


def show(f):
    return ''.join('(' + show(b) + ')' for b in f)


def line(cuts, budget=None):
    lab = {}
    for t in itertools.product(range(6), repeat=len(cuts) - 1):
        r = solve([(c, x, parse(f)) for (c, f, _), x in zip(cuts, (0,) + t)], budget=budget)
        if r is None:
            return None
        lab[','.join(map(str, t))] = r
    return {'k': 6, 'cuts': [[c, f, 0] for c, f, _ in cuts], 'lab': lab, 'repair': {}}


def norm(cuts):
    """a cut list up to order of cuts, order of branches and exchange of the colours"""
    c = [(col, tuple(sorted(canon(b) for b in parse(f))), u) for col, f, u in cuts]
    return min(tuple(sorted((col ^ x, f, u) for col, f, u in c)) for x in (0, 1))


def main():
    out = [line([(0, show(f), 0)]) for f in rooted(7)]
    for f, g, c in PAIRS:
        out.append(line([(0, f, 0), (c, g, 0)]))
        assert out[-1], (f, g, c)
    print(len(out), 'pieces with 6 edges', file=sys.stderr)
    theirs = {}
    for d in read(sys.argv[1]):
        theirs.setdefault(norm([(c, f, u if d['repair'] else 0) for c, f, u in d['cuts']]), d)
    for cuts in BIG:
        d = theirs.get(norm(cuts))
        src = 'certificate'
        if d is None:                              # the certificate may ask for less than we do
            d = theirs.get(norm([(c, f, 0) for c, f, _ in cuts]))
        if d is None:
            d, src = line(cuts, 300000), 'solved here'
        print(cuts, 'NOT FOUND' if d is None else f"{src}, {len(d['lab'])} labellings, {len(d['repair'])} repairs", file=sys.stderr)
        if d:
            out.append(d)
    for d in out:
        if not d['repair']:
            d = {**d, 'cuts': [[c, f, 0] for c, f, _ in d['cuts']]}
        print(json.dumps(d, separators=(',', ':')))


def pairs():
    for a in (1, 2, 3):
        for F, G in itertools.product(rooted(a + 1), rooted(7 - a)):
            for c in (0, 1):
                bad = [x for x in range(6) if solve([(0, 0, F), (c, x, G)]) is None]
                if bad and (a < 3 or F <= G):
                    print(show(F), '|', show(G), 'other colour' if c else 'same colour', 'no labelling for differences', bad)


if __name__ == '__main__':
    pairs() if sys.argv[2:] == ['pairs'] else main()
