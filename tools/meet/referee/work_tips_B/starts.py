# starts.py tipstarts.txt : section 3.  Re-check every start line and the six printed ones from the definition; path lengths reached for all m; then random whole trees.
from core import *
import sys, random, json
printed = {(2, 1): [0, 3, 2, 1], (2, 5): [0, 7, 3, 4, 2, 5, 6, 1], (2, 9): [0, 11, 3, 8, 2, 9, 5, 6, 4, 7, 10, 1], (3, 3): [0, 3, 2, 4, 6, 1, 5], (3, 4): [0, 4, 3, 5, 2, 7, 1, 6],
           (3, 8): [0, 8, 3, 9, 2, 6, 5, 7, 4, 11, 1, 10]}
def tree(A, m):
    E = []; n = 1; ends = []
    for k in (m,)+tuple(A):
        p = 0
        for _ in range(k): E.append((p, n)); p = n; n += 1
        ends.append(p)
    return E, ends[0], ends[1:]
def good(E, s, q, T):
    c = cut(E, s); return [y for y in T if alone(E, s, y) and alone_rule(E, s, y) and not (s[q] < s[y] < c or c <= s[y] < s[q])]
bad = 0; S = {}
def take(A, m, sl):
    global bad
    E, q, T = tree(A, m); s = dict(enumerate(sl)); ok = graceful(E, s) and s[0] == 0 and cut(E, s) and good(E, s, q, T); bad += not ok
    if ok: S.setdefault(A, set()).add((m, depth(E, s, q), tuple(sl)))
for (a, m), sl in printed.items(): take((a,), m, sl)
P = {a: sorted({m+3*j for m, t, _ in S[(a,)] for j in range(200) if t == 1}) for a in (2, 3)}
print('printed starts: leg 2 misses', [m for m in range(1, 300) if m not in P[2]], ' leg 3 misses', [m for m in range(1, 300) if m not in P[3]])
for line in open(sys.argv[1]):
    a = line.split('|')
    if len(a) > 5: take(tuple(map(int, a[0].split()[1:])), int(a[1].split()[1]), list(map(int, a[5].split())))
print('start lines wrong', bad)
for A in sorted(S, key=lambda A: (len(A), A)):
    R = {m+(2*t+1)*j for m, t, _ in S[A] if t <= 3 for j in range(400)}; miss = [m for m in range(1, 400) if m not in R]
    if len(miss) < 12: print('legs', A, 'misses m =', miss, ' largest depth used', max(t for m, t, _ in S[A] if t <= 3))
F = {}
for line in open(sys.argv[2]):
    t, K, f = json.loads(line)
    if isinstance(f, list): F[t, K] = f
rnd = random.Random(11); bad = big = N = 0; keys = [(A,)+x for A in S for x in S[A] if x[1] <= 3]
from collections import Counter
for _ in range(int(sys.argv[3])):
    A, m, t, sl = rnd.choice(keys); E, q, T = tree(A, m); s = dict(enumerate(sl)); T = good(E, s, q, T); r = rnd.randint(0, 25)
    for _j in range(r): E, s, w = fill(E, s, q, [zig(t)]); q = w[0]
    L = rnd.randint(1, 8)
    for _j in range(L): E, s = addleaf(E, s, 0)
    K = rnd.choice([k for tt, k in F if tt == t]) if t > 1 else rnd.randint(1, 150); legs = F[t, K] if t > 1 else nest(K, t); E, s, _w = fill(E, s, q, legs)
    # shape from the definition: distances and degrees
    deg = Counter(x for e in E for x in e); n = len(s); ok = graceful(E, s) and s[0] == 0 and deg[0] == 1+len(A)+L and deg[q] == K+1 and n == 1+sum(A)+L+m+r*(2*t+1)+2*K
    ok &= all(d <= 2 for u, d in deg.items() if u not in (0, q)) and all(alone(E, s, y) for y in T) and bool(T) and all(deg[y] == 1 for y in T); bad += not ok; big = max(big, n); N += 1
print('random whole trees', N, 'to', big, 'nodes, wrong', bad)
