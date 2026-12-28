#!/usr/bin/env python3
# fam.py: the family 0^c|X -> 0^(c+2)|X, graceful requests lost even with any shift.
import os, subprocess, sys
here = os.path.dirname(os.path.abspath(__file__))
CS = [int(x) for x in sys.argv[2:]]; LIM = int(os.environ.get('LIM', '27'))
for X in (sys.argv[1:2] or ('11', '22', '1')):
    for c in (CS or range(3, 20, 2)):
        ws = ['0' * c + '|' + X, '0' * (c + 2) + '|' + X]
        if 3 + c + 2 * len(X) + sum(map(int, X)) > LIM: break
        out = subprocess.run(['timeout', '100', os.path.join(here, 'gmet'), '1000000'], input='\n'.join(ws), capture_output=True, text=True).stdout.split('\n')
        if len(out) < 2 or not out[1]: break
        (w, n, one, r), (w2, n2, o2, r2) = out[0].split(), out[1].split(); n = int(n); n2 = int(n2)
        lost = [(a, b) for a in range(n) for b in range(n) if r[a * n + b] == '1' and all(r2[x * n2 + y] == '0' for x in range(a, a + 3) for y in range(b, b + 3))]
        und = sum(x.count('?') for x in (r, r2))
        print(X, c, n, 'met %d of %d' % (r.count('1'), len(r)), 'lost', len(lost), lost[:6], 'undecided', und, flush=True)
