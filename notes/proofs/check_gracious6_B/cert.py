"""Reader B: half (A). Checks every line of a certificate from the definitions in ../gracious6_B_30dec.md.
usage: python3 cert.py K FILE.jsonl.gz     exit 0 iff every line is right.  Also imported by the other programs here."""
import sys, json, gzip, itertools


def parse(s):
    """'(()())()' -> tuple of nested tuples, in written order"""
    stack = [[]]
    for ch in s:
        if ch == '(':
            stack.append([])
        elif ch == ')':
            t = tuple(stack.pop())
            stack[-1].append(t)
        else:
            raise ValueError('bad character')
    if len(stack) != 1:
        raise ValueError('unbalanced')
    return tuple(stack[0])


def canon(b):
    """a branch with its sub-branches sorted, so that equal shapes are equal tuples"""
    return tuple(sorted(canon(c) for c in b))


def edges(b):
    """edges of a branch, the edge to the cut node included"""
    return 1 + sum(map(edges, b))


def lay(cuts, labels, k):
    """cuts: [(colour, number, forest)]; labels in preorder. Returns (new numbers, new lengths) mod k."""
    it = iter(labels)
    num, length = [], []

    def go(parent, pcol, b):
        x = next(it)
        if type(x) is not int or not 0 <= x < k:
            raise ValueError('label out of range')
        num.append(x)
        length.append((parent - x if pcol == 1 else x - parent) % k)      # up minus down
        for c in b:
            go(x, 1 - pcol, c)
    for col, r, forest in cuts:
        for b in forest:
            go(r, col, b)
    if next(it, None) is not None:
        raise ValueError('too many labels')
    return num, length


def counts(xs, k):
    c = [0] * k
    for x in xs:
        c[x % k] += 1
    return c


def check_line(d, k):
    """None if the line is right, else a reason"""
    if d['k'] != k or not 1 <= len(d['cuts']) <= 3:
        return 'header'
    cuts = [(c, parse(f), full) for c, f, full in d['cuts']]
    if any(c not in (0, 1) or not f or full not in (0, 1) for c, f, full in cuts):
        return 'cut'
    E = sum(edges(b) for _, f, _ in cuts for b in f)
    if E % k:
        return 'edge total is not a multiple of k'
    p = E // k
    keys = [','.join(map(str, t)) for t in itertools.product(range(k), repeat=len(cuts) - 1)]
    if (set(d['lab']) | set(d['repair'])) - set(keys):
        return 'unknown key'
    for key in keys:
        r = [0] + [int(x) for x in key.split(',') if x]
        if key in d['lab']:
            try:
                num, ln = lay([(c, r[i], f) for i, (c, f, _) in enumerate(cuts)], d['lab'][key], k)
            except (ValueError, StopIteration, RuntimeError) as e:
                return f'lab {key}: {e!r}'
            if counts(num, k) != [p] * k or counts(ln, k) != [p] * k:
                return f'lab {key}: wrong counts'
        elif key in d['repair']:
            j, L = d['repair'][key]
            if not 0 <= j < len(cuts) or cuts[j][2] != 1 or len(L) != k:
                return f'repair {key}: cut not full'
            cj, fj, _ = cuts[j]
            for b in range(k):
                x = r[j] - b if cj == 1 else r[j] + b          # number of the kept neighbour
                old = (r[j] - x) % k                            # number that left with v, seen from x
                new = [(1 - cj, 0, (fj,))] + [(c, (r[i] - x) % k, f) for i, (c, f, _) in enumerate(cuts) if i != j]
                try:
                    num, ln = lay(new, L[b], k)
                except (ValueError, StopIteration, RuntimeError) as e:
                    return f'repair {key}/{b}: {e!r}'
                want_n = [p + (i == old) for i in range(k)]
                want_l = [p + (i == b) for i in range(k)]
                if counts(num, k) != want_n or counts(ln, k) != want_l:
                    return f'repair {key}/{b}: wrong counts'
        else:
            return f'key {key} missing'
    return None


def read(path):
    with (gzip.open(path, 'rt') if path.endswith('.gz') else open(path)) as f:
        return [json.loads(x) for x in f if x.strip()]


if __name__ == '__main__':
    k, lines = int(sys.argv[1]), read(sys.argv[2])
    bad = [(i + 1, w) for i, w in ((i, check_line(d, k)) for i, d in enumerate(lines)) if w]
    for b in bad[:5]:
        print('BAD line', *b)
    nl = sum(len(d['lab']) for d in lines)
    nr = sum(len(d['repair']) for d in lines)
    print(f'half (A), k={k}: {len(lines)} lines, {nl} labellings, {nr} repairs of {k} labellings each, {len(bad)} bad lines')
    sys.exit(bool(bad) or not lines)
