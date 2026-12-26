# The base: every OPEN line that drive left is labelled in one of its four forms (as it is, word reversed, places from the top, both), or shown impossible.
# usage: python3 settle.py DIR FROM TO        reads DIR/n25 .. DIR/n74 (output of drive), keeps results in DIR/settled and goes on from there. Every labelling is tested by one.cpp.
import subprocess, sys, os
D, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); keep = D + '/settled'; Y, I = set(), set()
def sides(w):
    g = [0, 0]
    for i, c in enumerate(w): g[i & 1] += max(int(c), 1); g[1 - (i & 1)] += c != '0'
    return g
def forms(w, p, q):
    g = sides(w); A = g[0]; B = g[(len(w) - 1) & 1]; return [(w, p, q), (w[::-1], q, p), (w, A-1-p, B-1-q), (w[::-1], B-1-q, A-1-p)]
def take(lines):
    for t in map(str.split, lines):
        if t and t[0] in ('Y', 'I'): (Y if t[0] == 'Y' else I).add((t[2], int(t[3]), int(t[4])))
if os.path.exists(keep): take(open(keep))
def run(req, lim, tries, full=0):
    s = ''.join(f"{sum(int(c)+1 for c in w)} {w} {p} {q}\n" for w, p, q in req)
    out = subprocess.run(['./one', str(lim), str(tries), str(full), '4'], input=s, capture_output=True, text=True).stdout.splitlines(True); take(out)
    open(keep, 'a').writelines(l for l in out if l[0] in 'YI')
for n in range(a, b + 1):
    ls = open(f'{D}/n{n}').read().splitlines(); assert any(l.startswith(f'n={n}:') for l in ls), n
    R = {(t[2], int(t[3]), int(t[4])) for t in (l.split() for l in ls if l.startswith('OPEN'))}
    left = lambda: [r for r in R if not any(x in Y or x in I for x in forms(*r))]
    for lim, tries in ((30000, 6), (1000000, 20)):
        if left(): run(left(), lim, tries)
    for lim in (1000000, 10000000, 60000000):
        if left(): run([x for r in left() for x in forms(*r)], lim, 30)
    if left(): run(left(), 300, 1, 10**12)
    print(n, 'open', len(R), 'labelled', sum(any(x in Y for x in forms(*r)) for r in R), 'impossible', [r for r in R if any(x in I for x in forms(*r))], 'left', left()[:9], flush=True)
