"""EXACT.md Lemmas 3-5: the drop, the lift and the unit move have the stated effect on N(t).
The regions are those of the text with a smaller lambda; every move whose stated hypotheses hold is
recounted from the edges.  usage: python3 moves.py n shape lambda trials"""
import sys, random
from exact import tree

n, shape, lam, trials = int(sys.argv[1]), sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
rng = random.Random(7); par = tree(n, shape, rng)
nb = [[] for _ in range(n)]; kids = [[] for _ in range(n)]
for i in range(1, n): kids[par[i]].append(i); nb[i].append(par[i]); nb[par[i]].append(i)
size = [1] * n; col = [0] * n
for u in range(n - 1, 0, -1): size[par[u]] += size[u]
for u in range(1, n): col[u] = 1 - col[par[u]]
pre = []; st = [0]
while st:
    u = st.pop(); pre.append(u); st.extend(sorted(kids[u], key=lambda c: -size[c]))
pos = [0] * n; x = [0] * n; c = [0, 0]
for k, u in enumerate(pre):
    pos[u] = k; x[u] = c[col[u]] if col[u] == 0 else n - 1 - c[1]; c[col[u]] += 1
at = [None] * n
for u in range(n): at[x[u]] = u
D = max(len(a) for a in nb)
local = [all(abs(pos[u] - pos[v]) <= lam for v in nb[u]) for u in range(n)]
R = 25 * D * D * lam; b0 = 2 * D * (R + lam) + lam
def delta(ch, t):
    return sum((abs(y - x[w]) > t) - (abs(x[u] - x[w]) > t) for u, y in ch.items() for w in nb[u])
def pick(lo, hi, colour):
    for _ in range(200):
        u = pre[rng.randint(lo, hi)]
        if col[u] == colour and local[u]: return u
done = {"drop": 0, "lift": 0, "unit": 0}; wrong = dict.fromkeys(done, 0)
for _ in range(trials):
    K = rng.randint(b0 + lam, n - b0 - lam - 2); t = n - 1 - K; h = rng.randrange(2)
    a = rng.randint(2 * lam, R)
    v = pick(K - a, K - a, h) or pick(K - 4 * lam, K - 2 * lam, h); u = pick(K + b0, K + b0 + lam, h)
    if v is not None and u is not None:
        done["drop"] += 1; wrong["drop"] += delta({v: x[u], u: x[v]}, t) != -len(nb[v])
    v = pick(K - b0 - lam, K - b0, h); u = pick(K + 2 * lam, K + 4 * lam, h)
    if v is not None and u is not None:
        done["lift"] += 1; wrong["lift"] += delta({v: x[u], u: x[v]}, t) != len(nb[u])
    v = pick(K - 10 * D * lam, K - 6 * D * lam, 1); r = pick(K - b0 - lam, K - b0, 1)
    if v is None or r is None or len(nb[v]) != 2: continue
    y = min(x[w] for w in nb[v]) + t + 1; w = at[y]
    if col[w] != 1 or not local[w]: continue
    done["unit"] += 1; wrong["unit"] += delta({v: y, w: x[r], r: x[v]}, t) != len(nb[w]) - 1
print(shape, "n", n, "lambda", lam, "moves checked", done, "wrong", wrong)
