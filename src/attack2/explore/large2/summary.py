# Least runs found per leafy tree (first pass and the 4 retries), tallied by n; and by k (inner vertices).
import collections, glob
best = {}
for fn in sorted(glob.glob('samples/leafy*.out')):
    for l in open(fn):
        f = l.split(); t = f[0]; r = int(f[3].split('=')[1])
        if t not in best or (r >= 0 and (best[t] < 0 or r < best[t])): best[t] = r
for n in (25, 30, 40, 50, 80):
    ts = [t for t in best if t.startswith(f'leafy{n}_')]
    c = collections.Counter(best[t] for t in ts)
    print(f'n={n}: trees {len(ts)}, found {sum(v for k, v in c.items() if k >= 0)}, least runs found:',
          ', '.join(f'{k}:{c[k]}' for k in sorted(c) if k >= 0), f'| not found {c[-1]}')
print('by k (inner vertices), n = 40, 50, 80 pooled:')
byk = collections.defaultdict(list)
for t in best:
    n = int(t[5:7]); k = int(t.split('_k')[1].split('min')[0])
    if n >= 40: byk['k<=9' if k <= 9 else 'k10-16' if k <= 16 else 'k>=17'].append(best[t])
for b in ('k<=9', 'k10-16', 'k>=17'):
    c = collections.Counter(byk[b]); print(' ', b, len(byk[b]), 'trees:', ', '.join(f'{"nf" if k < 0 else k}:{c[k]}' for k in sorted(c)))
