"""Compare the failing pieces with exactly k edges with what the sum of lengths alone forbids.
Sum rule: if every new node has weight (+degree on top, -degree below) equal to c mod g, g = gcd(k, all differences),
then a difference t can have a labelling only if  s*nw*t + (c-1)*k(k-1)/2 = 0 mod g   (nw new edges at the second cut
node, s = +1 if it is on top).  usage: python3 sumrule.py K [stars]      needs ./sumrule.bin (g++ -O3 sumrule.cpp)"""
import os, sys, itertools, subprocess, tempfile
from math import gcd
from multiprocessing import Pool
here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(here, '..', '..', 'notes', 'proofs', 'check_gracious6_B'))
from trees import rooted

show = lambda t: '(' + ''.join(map(show, t)) + ')'
word = lambda f: '+'.join(map(show, f))
isstar = lambda b: all(not x for x in b)

def layout(k, cuts):
    """node list (parent, root number, parent colour, twin) and the weights of the new nodes"""
    rows, wt = [], []
    def walk(f, p, pcol, r):
        prev = {}
        for b in f:
            i = len(rows)
            rows.append((p, r, pcol, prev.get(b, -1)))
            prev[b] = i
            col = 1 - pcol                                  # colour 1 = top (parent colour 0 gives length x - parent)
            wt.append((1 if col else -1) * (1 + len(b)))
            walk(b, i, col, 0)
    for c, r, f in cuts:
        walk(f, -1, c, r)
    return rows, wt

def jobs(k, pieces):
    out = []
    for t in itertools.product(range(k), repeat=len(pieces) - 1):
        rows, _ = layout(k, [(c, r, f) for (c, f), r in zip(pieces, (0,) + t)])
        out.append('%d %d\n' % (k, k) + ''.join('%d %d %d %d\n' % row for row in rows))
    return ''.join(out)

def predicted(k, pieces):
    _, wt = layout(k, [(c, 0, f) for c, f in pieces])
    g = k
    for w in wt:
        g = gcd(g, w - wt[0])
    c, S = wt[0], k * (k - 1) // 2
    if len(pieces) == 1:
        return [0] if (c - 1) * S % g else []
    col, f = pieces[1]
    s = 1 if col == 1 else -1
    return [t for t in range(k) if (s * len(f) * t + (c - 1) * S) % g]

def run(chunk):
    k, table = chunk
    r = subprocess.run([os.path.join(here, 'sumrule.bin')], input=''.join(jobs(k, p) for p in table), capture_output=True, text=True, check=True).stdout.split()
    out, i = [], 0
    for p in table:
        n = k if len(p) > 1 else 1
        out.append([t for t in range(n) if r[i + t] == '0'])
        i += n
    assert i == len(r)
    return out

if __name__ == '__main__':
    k, only = int(sys.argv[1]), 'stars' in sys.argv
    forests = {a: [f for f in rooted(a + 1) if not only or all(map(isstar, f))] for a in range(1, k + 1)}
    one = [[(0, f)] for f in forests[k]]
    two = []
    for a in range(1, k // 2 + 1):
        pairs = itertools.product(forests[a], forests[k - a]) if a < k - a else itertools.combinations_with_replacement(forests[a], 2)
        two += [[(0, x), (c, y)] for x, y in pairs for c in (0, 1)]
    lines = []
    with Pool(4) as P:
        for name, table in (('one node', one), ('two nodes', two)):
            res = sum(P.map(run, [(k, table[i:i + 50]) for i in range(0, len(table), 50)], chunksize=1), [])
            n = dict(fail=0, exact=0, more=0, unpredicted=0, unp_nonstar=0, pred_nonstar=0)
            for p, d in zip(table, res):
                q = predicted(k, p)
                assert set(q) <= set(d), ('the sum rule is wrong', p, q, d)
                if not d: continue
                star = all(isstar(b) for _, f in p for b in f)
                n['fail'] += 1
                if d == q: n['exact'] += 1; kind = 'sum'
                elif q: n['more'] += 1; kind = 'sum and more'
                else: n['unpredicted'] += 1; kind = 'not the sum'; n['unp_nonstar'] += not star
                n['pred_nonstar'] += bool(q) and not star
                lines.append('%s | %s | fails %s | sum %s | %s%s' % (name, ' | '.join(word(f) + ('' if not i else ' (%s)' % ('same' if c == 0 else 'other')) for i, (c, f) in enumerate(p)),
                             d, q, kind, '' if star else ' | not stars'))
            print('k=%d %s%s: %d pieces, %d fail: %d exactly as the sum says, %d the sum and more, %d not the sum (%d of those not stars)'
                  % (k, name, ' (stars only)' if only else '', len(table), n['fail'], n['exact'], n['more'], n['unpredicted'], n['unp_nonstar']), flush=True)
    open(os.path.join(os.environ.get('OUT', here), 'sumrule_k%d%s.txt' % (k, '_stars' if only else '')), 'w').write('\n'.join(lines) + '\n')
