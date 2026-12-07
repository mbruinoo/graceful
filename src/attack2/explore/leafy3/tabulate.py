# Least number of conveyor runs after a caterpillar seed (cvsearch output) against visible features.
import sys
from collections import Counter, defaultdict
from lib3 import features
def load(n):
    inp = {}
    for l in open(f'leafy_{n}.txt'):
        f = l.split(); inp[f[0]] = [tuple(map(int, x.split('-'))) for x in f[1:]]
    out = {}
    for l in open(f'cv{n}.out'):
        f = l.split(); out[f[0]] = int(f[1][5:].split('(')[0])
    return inp, out
rows = []
for n in range(int(sys.argv[1]), int(sys.argv[2]) + 1):
    inp, out = load(n)
    for t, E in inp.items():
        F = features(n, E); F['n'] = n; F['runs'] = out[t]; F['tag'] = t; rows.append(F)
def table(key):
    T = defaultdict(Counter)
    for F in rows: T[key(F)][F['runs']] += 1
    for k in sorted(T): print(f'   {str(k):>14}: ' + '  '.join(f'{r} runs: {T[k][r]}' for r in sorted(T[k])))
print('by n'); table(lambda F: F['n'])
print('by skeleton type'); table(lambda F: F['type'])
print('by number of hard vertices'); table(lambda F: F['hard'])
print('by skeleton diameter'); table(lambda F: F['sdiam'])
print('by number of skeleton branch vertices'); table(lambda F: F['branch'])
print('trees needing >= 2 runs:')
for F in rows:
    if F['runs'] >= 2: print(f"   n={F['n']} runs={F['runs']} type={F['type']} hard={F['hard']} sdiam={F['sdiam']} branch={F['branch']} {F['tag']}")
