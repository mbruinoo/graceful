"""Sibling sets: a won position and every non-dead move from it, each with exact F. python3 sib.py scratch out sizes... per_size"""
import sys, pickle, random
from common import *
from feats import facts

S, out, per = sys.argv[1], sys.argv[2], int(sys.argv[-1])
rng = random.Random(7)
sets = []
for n in map(int, sys.argv[3:-1]):
    rows = pickle.load(open(f"{S}/p{n}.pkl", "rb"))
    pool = [(adj, p) for adj, got, F in rows for p, f in zip(got, F) if f > 0]
    rng.shuffle(pool)
    texts, got = [], []
    for adj, p in pool:
        t = Tree(adj)
        kids = [(q, m) for q, m in moves(t, n, p) if q[1] and not is_dead(n, q)]
        if len(kids) < 2:
            continue
        got.append((n, adj, kids, len(texts)))
        texts += [text(t, q) for q, _ in kids]
        if len(got) >= per:
            break
    F = exact(n, texts)
    for n_, adj, kids, a in got:
        t = Tree(adj)
        f = F[a:a + len(kids)]
        if sum(f) > 0:
            sets.append(dict(n=n_, adj=adj, kids=[q for q, _ in kids], mult=[m for _, m in kids], F=f,
                             x=[facts(t, n_, q)[0] for q, _ in kids]))
pickle.dump(sets, open(out, "wb"))
print(len(sets), sum(len(s["F"]) for s in sets), "children; share with F>0", round(sum(f > 0 for s in sets for f in s["F"]) / sum(len(s["F"]) for s in sets), 3))
