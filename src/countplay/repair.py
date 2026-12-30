"""One round of repair: sibling sets from the model's own games. Where its move would lose, the game goes on with a winning
move instead (picked by its share of ways). python3 repair.py seed minutes out.pt"""
import sys, random, time, math, subprocess, os
import torch
from common import *
from feats import facts
from play_count import PLAYERS
import net as N

seed, minutes, out = int(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
rng = random.Random(seed)
M = PLAYERS["model"]
procs = {}


def solver(n, texts):
    if n not in procs:
        procs[n] = subprocess.Popen([os.path.join(HERE, "count")], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
        procs[n].stdin.write(f"{n}\n")
    p = procs[n]
    F = []
    for s in texts:
        p.stdin.write(s + "\n")
        p.stdin.flush()
        F.append(float(p.stdout.readline()))
    return F


sets, t0, games = [], time.time(), 0
while time.time() - t0 < 60 * minutes:
    n = rng.choice([12, 13, 14, 15, 16, 17, 18])
    adj = random_tree(n, rng)
    t = Tree(adj)
    F = solver(n, [text(t, start(t, v)) for v in range(n)])
    good = [v for v in range(n) if F[v] > 0]
    if not good:
        continue
    pos = start(t, rng.choice(good))
    games += 1
    while pos[1]:
        kids = [(q, m) for q, m in moves(t, n, pos) if not is_dead(n, q)]
        if any(not q[1] for q, _ in kids):
            break
        F = solver(n, [text(t, q) for q, _ in kids])
        z = M.many(t, n, [q for q, _ in kids])
        pick = max(range(len(kids)), key=z.__getitem__)
        if len(kids) > 1:
            sets.append(dict(n=n, adj=adj, kids=[q for q, _ in kids], mult=[m for _, m in kids], F=F))
        if F[pick] == 0:
            pick = rng.choices(range(len(kids)), weights=[m * f for (_, m), f in zip(kids, F)])[0]
        pos = kids[pick][0]
d = N.Sets(sets)
torch.save({k: getattr(d, k) for k in ("G", "I", "C", "P", "mult", "F", "ioff", "coff", "soff")}, out, pickle_protocol=4)
print("games", games, "sets", len(sets), int(time.time() - t0), "s")
