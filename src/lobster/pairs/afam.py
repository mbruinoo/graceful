#!/usr/bin/env python3
# afam.py: alpha requests (p,q) in families growing in one parameter; lost = met by the smaller, impossible at every (p+x, q+y), 0 <= x, y <= growth of that side.
import os, subprocess
here = os.path.dirname(os.path.abspath(__file__))
BUD = os.environ.get('BUD', '1000000')
def run(a, b):
    out = subprocess.run(['timeout', '60', os.path.join(here, 'met'), BUD], input=a + '\n' + b, capture_output=True, text=True).stdout.split('\n')
    if len(out) < 2 or not out[1]: return None
    return [o.split() for o in out[:2]]
def lost(x, y):
    (w, n, A, B, one, r), (w2, n2, A2, B2, _, r2) = x, y; A, B, A2, B2 = map(int, (A, B, A2, B2))
    cols = lambda q: range(q, q + B2 - B + 1) if one == '0' else [0]
    return [(p, q) for p in range(A) for q in range(B) if r[p * B + q] == '1' and all(r2[i * B2 + j] in '0x' for i in range(p, p + A2 - A + 1) for j in cols(q))]
def fam(title, f, g, ks):
    bad = []; ok = []
    for k in ks:
        res = run(f(k), g(k))
        if res is None: break
        (bad if lost(*res) else ok).append(k)
    print('%-52s loses at k = %s ; keeps at k = %s' % (title, bad, ok), flush=True)
for X in ('1', '11', '22', '111|-', '0|11'):
    fam('two bare leaves: 0^k|%s -> 0^(k+2)|%s' % (X, X), lambda k: '0' * k + '|' + X, lambda k: '0' * (k + 2) + '|' + X, range(1, 26))
fam('two bare leaves: 11|0^k|1111', lambda k: '11|' + '0' * k + '|1111', lambda k: '11|' + '0' * (k + 2) + '|1111', range(1, 22))
for o in (1, 2, 3):
    fam('two leaves on a branch: k %d -> k+2 %d (one spine node)' % (o, o), lambda k: '%d%d' % (min(k, o), max(k, o)), lambda k: '%d%d' % (min(k + 2, o), max(k + 2, o)), range(1, 8))
    fam('two leaves on a branch: k|%d%d -> (k+2)|..' % (o, o), lambda k: '%d|%d%d' % (k, o, o), lambda k: '%d|%d%d' % (k + 2, o, o), range(1, 8))
# three spine nodes: the latest losses found for the bare-leaf rule, and a branch that gets two more leaves
fam('two bare leaves: 11|0^k|222', lambda k: '11|' + '0' * k + '|222', lambda k: '11|' + '0' * (k + 2) + '|222', range(1, 32))
d = lambda k: chr(48 + k)      # a branch with more than 9 leaves is written with the characters after '9'
fam('two leaves on a branch: 11|1k|11', lambda k: '11|1' + d(k) + '|11', lambda k: '11|1' + d(k + 2) + '|11', range(0, 21))
