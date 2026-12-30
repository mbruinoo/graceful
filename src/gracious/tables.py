"""The two tables of pieces with exactly k edges, and whether every failing one is made of stars only.
One node: every set of branches with k edges.  Two nodes: a edges at one, k-a at the other, same or other colour;
it fails if some difference between the two cut numbers has no labelling.  (Plain labellings; no repair.)
usage: python3 tables.py K        (writes tables_kK.txt: every failing piece)"""
import os, sys, itertools
from multiprocessing import Pool
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, '..', '..', 'notes', 'proofs', 'check_gracious6_B'))
from two6 import solve1
from trees import rooted

show = lambda t: '(' + ''.join(map(show, t)) + ')'
word = lambda f: '+'.join(map(show, f))
size = lambda t: 1 + sum(map(size, t))
def lab_ok(k, cuts, lab):                       # check a labelling from the definition
    it, num, ln = iter(lab), [], []
    def go(p, pc, b):
        x = next(it); num.append(x); ln.append(((p - x) if pc else (x - p)) % k)
        for c in b: go(x, 1 - pc, c)
    for c, r, f in cuts:
        for b in f: go(r, c, b)
    return sorted(num) == sorted(ln) == list(range(k))
def fails(job):
    k, pieces = job                              # pieces: [(colour, forest)]
    bad = []
    for t in itertools.product(range(k), repeat=len(pieces) - 1):
        cuts = [(c, r, f) for (c, f), r in zip(pieces, (0,) + t)]
        lab = solve1(cuts, k)
        if lab is None: bad.append(t[0] if t else 0)
        else: assert lab_ok(k, cuts, lab)
    return bad
stars = lambda pieces: all(not leaf for _, f in pieces for b in f for leaf in b)   # every branch: a node with leaves only

if __name__ == '__main__':
    k = int(sys.argv[1])
    forests = {a: rooted(a + 1) for a in range(1, k + 1)}     # a rooted tree with a+1 nodes = branches with a edges in all
    one = [[(0, f)] for f in forests[k]]
    two = []
    for a in range(1, k // 2 + 1):
        pairs = itertools.product(forests[a], forests[k - a]) if a < k - a else itertools.combinations_with_replacement(forests[a], 2)
        two += [[(0, x), (c, y)] for x, y in pairs for c in (0, 1)]
    out = []
    with Pool(4) as P:
        for name, table in (('one node', one), ('two nodes', two)):
            res = P.map(fails, [(k, p) for p in table], chunksize=1)
            bad = [(p, d) for p, d in zip(table, res) if d]
            other = [(p, d) for p, d in bad if not stars(p)]
            print('k=%d %s: %d pieces, %d fail, of them %d NOT made of stars' % (k, name, len(table), len(bad), len(other)), flush=True)
            for p, d in bad:
                out.append('%s | %s%s | differences without a labelling: %s%s' % (name, word(p[0][1]),
                    ' | %s (%s colour)' % (word(p[1][1]), 'same' if p[1][0] == 0 else 'other') if len(p) > 1 else '',
                    d if len(p) > 1 else '-', '' if stars(p) else ' | NOT STARS'))
    open(os.path.join(here, 'tables_k%d.txt' % k), 'w').write('\n'.join(out) + '\n')
