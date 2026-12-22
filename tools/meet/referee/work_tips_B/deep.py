# deep.py table.jsonl small.txt : the fillings for t = 2 and 3, every K.  The data are the authors', the check is mine.
# Why finitely many sizes are enough.  In a class K = K0 + T n every patch slot and every patch length is a linear function of n, and so are the lengths to be
# restored (removed pairs, plus the even numbers <= t, minus the even slots above 2K, all of which lie in the low window).  If two lists of k linear functions agree as
# multisets for k + 1 values of n, then some f in the first list meets the same g in the second list twice (pigeonhole), so f = g; strike both and repeat.
# So a filling that is right for n = 0..k is right for every n >= 0.  Windows keep their order since the speeds 2z grow with z.
from core import *
import json, sys
bad = 0; cls = {}; first = {}
for line in open(sys.argv[1]):
    r = json.loads(line); t, K0, T = r['t'], r['K'], r['T']
    if t not in (2, 3) or 'fail' in r: continue
    S0 = 2*K0+2*t+1; sp = {}
    for (a, b), z in zip(r['windows'], r['zones']):
        for i in range(a, b+1): sp[i] = 2*z; sp[S0-i] = 2*(T-z)
    k = 2*len(r['legs']); ok = r['windows'][0][0] == t+1 and r['windows'][0][1] >= 2*t and r['zones'][0] == 0 and list(r['zones']) == sorted(set(r['zones']))
    ok &= all(r['windows'][j][1] < r['windows'][j+1][0] for j in range(len(r['windows'])-1)) and sorted(x for l in r['legs'] for x in l) == sorted(sp)
    ok &= r['windows'][-1][1] <= S0//2 and (r['zones'][-1]*2 < T or r['windows'][-1][1] == S0//2)
    for n in range(k+2):
        K = K0+T*n; S = S0+2*T*n; gone = set()
        for (a, b), z in zip(r['windows'], r['zones']): gone |= set(range(a+2*z*n, b+2*z*n+1))
        legs = [(i, S-i) if i % 2 == 0 else (S-i, i) for i in range(t+1, t+K+1) if i not in gone]+[(x+sp[x]*n, y+sp[y]*n) for x, y in r['legs']]
        ok &= len(legs) == K and okfill(legs, t)
    bad += not ok; cls.setdefault(t, []).append((K0, T))
small = {}
for line in open(sys.argv[2]):
    t, K, f = json.loads(line)
    if t in (2, 3) and isinstance(f, list): bad += not (len(f) == K and okfill(f, t)); small[t, K] = f
for t in (2, 3):
    miss = [K for K in range(1, 400) if (t, K) not in small and not any(K >= a and (K-a) % T == 0 for a, T in cls[t])]
    print('t', t, 'classes', len(cls[t]), 'K without a filling:', miss)
print('wrong', bad)
