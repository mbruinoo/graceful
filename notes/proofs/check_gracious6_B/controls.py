"""Controls that must fail.
controls.py A K CERT            spoil the certificate 4 x 300 times; each spoiled line must be refused by cert.py
controls.py B K CERT AVOID I N  CERT = an irredundant list: leave out one line at a time (lines I, I+N, ...)
                                and count how often the outcome of avoid.cpp changes; the larger pieces (more than K edges) must all count"""
import sys, copy, random, subprocess, os, tempfile
from cert import read, check_line
if sys.argv[1] == 'A':
    k, L, rng = int(sys.argv[2]), read(sys.argv[3]), random.Random(7)
    R = [d for d in L if d['repair']]

    def number(d):
        key = rng.choice(list(d['lab']))
        i = rng.randrange(len(d['lab'][key]))
        d['lab'][key][i] = (d['lab'][key][i] + rng.randrange(1, k)) % k

    def repnumber(d):
        x = d['repair'][rng.choice(list(d['repair']))][1][rng.randrange(k)]
        i = rng.randrange(len(x))
        x[i] = (x[i] + rng.randrange(1, k)) % k

    def lostkey(d):
        w = d['repair'] if d['repair'] and rng.random() < .5 else d['lab']
        del w[rng.choice(list(w))]

    def notfull(d):
        d['cuts'][next(iter(d['repair'].values()))[0]][2] = 0
    fail = 0
    for name, f, pool in (('one number changed in lab', number, L), ('one number changed in repair', repnumber, R),
                          ('one key removed', lostkey, L), ('repaired cut no longer marked full', notfull, R)):
        pool = [d for d in pool if d['lab'] or f is not number]
        hit = 0
        for _ in range(300):
            d = copy.deepcopy(rng.choice(pool))
            assert check_line(d, k) is None
            f(d)
            hit += check_line(d, k) is not None
        fail += hit < 300
        print(f'control A, {name}: {hit} of 300 refused')
    sys.exit(bool(fail))
k, cert, avoid, i0, step = sys.argv[2], sys.argv[3], sys.argv[4], int(sys.argv[5]), int(sys.argv[6])
WANT = {'6': 'largest: 10 edges', '7': 'largest: 12 edges'}[k]
n, t = len(read(cert)), tempfile.mktemp()


def run(drop):
    subprocess.run([sys.executable, 'prep.py', k, cert, t], check=True, env={**os.environ, 'DROP': str(drop) if drop else ''})
    try:
        return subprocess.run([avoid, t], capture_output=True, text=True, timeout=1.0, env={'LIMIT': '330'}).stdout.splitlines()[-1]
    except subprocess.TimeoutExpired:
        return 'NOT SETTLED (stopped)'


want = run(0)
assert want == WANT, want
same, open_, tot = [], 0, 0
for i in range(i0, n + 1, step):
    r = run(i)
    tot += 1
    open_ += 'NOT' in r
    if r == want:
        same.append(i)
print(f'control B, k={k}, one line left out, {tot} times: {open_} times not settled, {tot-open_-len(same)} times larger trees left over, '
      f'{len(same)} times the largest left-over tree is the same {len(same) and same}')
from cert import parse, edges
big = [i for i, d in enumerate(read(cert), 1) if sum(edges(b) for _, f, _ in d['cuts'] for b in parse(f)) > int(k)]
if set(big) & set(same):
    sys.exit('CONTROL FAILED: a larger piece could be left out')
