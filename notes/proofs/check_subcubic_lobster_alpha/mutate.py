#!/usr/bin/env python3
"""Does check.py notice damage?  python3 mutate.py N: drops N random rows, one at a time, then swaps two places in N rows.  4 processes."""
import subprocess, random, sys, os, tempfile
from concurrent.futures import ThreadPoolExecutor
here = os.path.dirname(os.path.abspath(__file__)); L = [l for l in open(here + '/table.txt') if l[0] != '#']; random.seed(5); N = int(sys.argv[1])
def fails(rows):
    with tempfile.NamedTemporaryFile('w', suffix='.txt') as t:
        t.writelines(rows); t.flush()
        return subprocess.run([sys.executable, here + '/check.py', t.name, here + '/direct.txt'], capture_output=True).returncode != 0
def swap(i):
    x = L[i].split(); a, b = random.sample(range(3, len(x)), 2); x[a], x[b] = x[b], x[a]; return L[:i] + [' '.join(x) + '\n'] + L[i + 1:]
with ThreadPoolExecutor(4) as p:
    print('unchanged table fails:', fails(L))
    print('one row dropped: noticed', sum(p.map(fails, [L[:i] + L[i + 1:] for i in random.sample(range(len(L)), min(N, len(L)))])), "of", min(N, len(L)))
    long = [i for i in range(len(L)) if len(L[i].split()) > 6]
    print('two places swapped: noticed', sum(p.map(fails, [swap(i) for i in random.sample(long, N)])), 'of', N)
