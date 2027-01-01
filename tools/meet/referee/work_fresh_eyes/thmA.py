"""Theorem A from the statement: exhaustive small, random large, recipe counts, the leaf form."""
import itertools, random, sys
from common import *

def recipes(h):
    S = list(range(-h, h + 1))
    out = []
    for s in itertools.permutations(S):          # s[i] = r - pi(r)
        pi = [r - d for r, d in zip(S, s)]
        if all(-h <= x <= h for x in pi): out.append(tuple(pi))
    return out

def build(m, E, v, h, H, R, choose):
    """E graceful on 0..m-1, v = node on 0; H graceful on 0..h"""
    k = 2 * h + 1
    adj = {x: [] for x in range(m)}
    for a, b in E: adj[a].append(b); adj[b].append(a)
    new = list(H)
    nodes = set(range(h + 1))
    st = [(v, None)]
    while st:
        x, par = st.pop()
        for y in adj[x]:
            if y == par: continue
            pi = (0,) * k if x == v else choose(R)
            for r in range(-h, h + 1):
                a = k * y + r
                nodes.add(a)
                new.append((a, 0 if x == v else k * x + pi[r + h]))
            st.append((y, x))
    assert len(new) == len(nodes) - 1
    return new, sorted(nodes)

for h in range(1, 5):
    R = recipes(h)
    print("k", 2*h+1, "recipes", len(R), "one-to-one", sum(len(set(p)) == 2*h+1 for p in R))

# exhaustive: all T' (m <= 5), v on 0, all recipe choices, h = 0,1,2, all H
cnt = 0
for h in (0, 1, 2):
    R = recipes(h); Hs = list(graceful_trees(h + 1))
    for m in range(1, 6 if h < 2 else 5):
        for E in graceful_trees(m):
            nonroot = len([e for e in E if 0 not in e])
            for H in Hs:
                for ch in itertools.product(R, repeat=nonroot):
                    it = iter(ch)
                    new, nodes = build(m, E, 0, h, H, R, lambda _: next(it))
                    assert is_graceful(new, nodes), (m, E, h, H, ch)
                    assert len(nodes) == (2*h+1)*(m-1)+h+1
                    cnt += 1
print("exhaustive cases ok", cnt)
rng = random.Random(7); cnt = 0
RC = {h: recipes(h) for h in range(5)}
for t in range(4000):
    h = rng.choice([0, 1, 2, 3, 4]); m = rng.randint(2, 60)
    R = RC[h]
    E = random_graceful(m, rng) if m <= 14 else [(0, i) for i in range(1, m)]
    if m > 14:   # paths/caterpillar-like large: zigzag path
        seq = [i // 2 if i % 2 == 0 else m - 1 - i // 2 for i in range(m)]
        E = [(seq[i], seq[i+1]) for i in range(m - 1)]
    H = random_graceful(h + 1, rng)
    new, nodes = build(m, E, 0, h, H, R, rng.choice)
    assert is_graceful(new, nodes); cnt += 1
print("random ok", cnt)
