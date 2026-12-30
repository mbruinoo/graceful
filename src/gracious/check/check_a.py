"""(A): every labelling in every certificate line is right."""
import sys, itertools
from common import load, parse_forest

def preorder(cuts):
    """cuts: list of (cut_colour, forest). Returns for each new node (in label order) the pair
    (parent reference, own colour); a parent reference is ('cut', i) or ('new', idx)."""
    nodes = []
    def walk(b, parent, pcol):
        idx = len(nodes)
        col = 1 - pcol
        nodes.append((parent, col))
        for c in b:
            walk(c, ('new', idx), col)
    for i, (col, forest) in enumerate(cuts):
        for b in forest:
            walk(b, ('cut', i), col)
    return nodes

def measure(k, nodes, cutnum, lab):
    assert len(lab) == len(nodes), 'wrong number of labels'
    nc = [0] * k
    ec = [0] * k
    for i, (parent, col) in enumerate(nodes):
        x = lab[i]
        assert type(x) is int and 0 <= x < k, 'label out of range'
        kind, j = parent
        y = cutnum[j] if kind == 'cut' else lab[j]
        nc[x] += 1
        up, down = (x, y) if col == 1 else (y, x)
        ec[(up - down) % k] += 1
    return nc, ec

def check_line(k, d, stats):
    assert d['k'] == k
    cuts = d['cuts']
    n = len(cuts)
    assert 1 <= n <= 3
    forests = []
    for col, text, full in cuts:
        assert col in (0, 1) and full in (0, 1)
        f = parse_forest(text)
        assert f, 'empty forest'
        forests.append(f)
    base = [(cuts[i][0], forests[i]) for i in range(n)]
    nodes = preorder(base)
    m = len(nodes)
    assert m % k == 0 and m > 0, 'edges taken not a multiple of k'
    p = m // k
    keys = {','.join(map(str, t)): t for t in itertools.product(range(k), repeat=n - 1)}
    lab, rep = d['lab'], d.get('repair', {})
    assert set(lab) <= set(keys) and set(rep) <= set(keys), 'stray key'
    for key, t in keys.items():
        assert key in lab or key in rep, 'missing key %r' % key
        r = (0,) + t
        if key in lab:
            nc, ec = measure(k, nodes, r, lab[key])
            assert nc == [p] * k and ec == [p] * k, 'bad lab labelling %r' % key
            stats['lab'] += 1
        if key in rep:
            j, L = rep[key]
            assert 0 <= j < n and cuts[j][2] == 1, 'repair on a cut not flagged full'
            assert len(L) == k
            vcol = cuts[j][0]
            branch_v = tuple(forests[j])
            others = [i for i in range(n) if i != j]
            new = [(1 - vcol, [branch_v])] + [base[i] for i in others]
            nn = preorder(new)
            assert len(nn) == p * k + 1
            for b in range(k):
                x = (r[j] - b) % k if vcol == 1 else (r[j] + b) % k
                a = b if vcol == 1 else (-b) % k
                num = [0] + [(r[i] - x) % k for i in others]
                nc, ec = measure(k, nn, num, L[b])
                wn = [p] * k; wn[a] += 1
                we = [p] * k; we[b] += 1
                assert nc == wn and ec == we, 'bad repair labelling key %r b=%d' % (key, b)
                stats['rep'] += 1

def run(k, path):
    stats = {'lab': 0, 'rep': 0}
    lines = load(path)
    bad = 0
    for i, d in enumerate(lines):
        try:
            check_line(k, d, stats)
        except (AssertionError, IndexError, KeyError) as e:
            bad += 1
            if bad <= 10:
                print('line', i + 1, 'FAILS:', e)
    print('(A) k=%d: %d lines, %d lab labellings, %d repair labellings, %d bad lines'
          % (k, len(lines), stats['lab'], stats['rep'], bad))
    return bad == 0

if __name__ == '__main__':
    sys.exit(0 if run(int(sys.argv[1]), sys.argv[2]) else 1)
