"""How narrow is the choice in a won position? Play only winning moves (chosen at random) on random trees and let the exact
solver label every waiting node and every placement along the way. Placements are also split by where the new number falls:
at an end of a block of unused numbers, or inside it (cutting the block). python3 choices.py n games"""
import sys, random, json
from collections import defaultdict
import numpy as np
from model import runs_of
from play import Player, Tree, random_tree

n, GAMES = int(sys.argv[1]), int(sys.argv[2])
sys.argv = ["", "player128.pt", "128", "2", str(n), "0"]
exec(open("losses.py").read().split("games, texts = [], []")[0])  # canon, text, solve
rng = random.Random(100 + n)
games = []
for _ in range(GAMES):
    games.append(dict(tree=Tree(random_tree(n, rng))))
starts = [text(g["tree"], n - 1, 1, [(0, False, (v, -1))], 0) for g in games for v in range(n)]
lab = solve(starts)
for k, g in enumerate(games):
    good = [v for v in range(n) if lab[k * n + v]]
    g.update(l=n - 1, used=1, waiting=[(0, False, (rng.choice(good), -1))])
node_share, place_share, cut = defaultdict(list), defaultdict(list), defaultdict(lambda: [0, 0])  # (where, move number) -> [kept, made]
active = games
for move in range(1, n):
    texts = []
    for g in active:
        t, l, used, waiting = g["tree"], g["l"], g["used"], g["waiting"]
        g["pick"], g["opts"] = [], []
        for i in range(len(waiting)):
            g["pick"].append(len(texts))
            texts.append(text(t, l, used, waiting, i))
            opts = []
            for u, new in player.moves(t, n, l, used, waiting, i):
                opts.append((len(texts), u, new))
                texts.append(text(t, l - 1, u, new, -1))
            g["opts"].append(opts)
    lab = solve(texts)
    nxt = []
    for g in active:
        wins = [i for i, a in enumerate(g["pick"]) if lab[a]]
        assert wins, "a won position has a winning node"
        if len(g["pick"]) > 1:
            node_share[move].append(len(wins) / len(g["pick"]))
        i = rng.choice(wins)
        opts = g["opts"][i]
        good = [o for o in opts if lab[o[0]]]
        assert good
        if len(opts) > 1:
            place_share[move].append(len(good) / len(opts))
            runs = runs_of(n, g["used"])
            for a, u, new in opts:
                y = next(v for v in range(n) if (u ^ g["used"]) >> v & 1)
                lo, hi = next((p, q) for p, q in runs if p <= y <= q)
                where = "end of a block" if y in (lo, hi) else "inside a block"
                cut[where, move][0] += lab[a]
                cut[where, move][1] += 1
        _, g["used"], g["waiting"] = rng.choice(good)
        g["l"] -= 1
        if g["waiting"]:
            nxt.append(g)
    active = nxt
m = lambda d: {k: round(float(np.mean(v)), 2) for k, v in d.items()}
ends, inside = "end of a block", "inside a block"
total = {w: [sum(v[j] for k, v in cut.items() if k[0] == w) for j in (0, 1)] for w in (ends, inside)}
both = [t for t in range(1, n) if (ends, t) in cut and (inside, t) in cut]
weight = {t: cut[inside, t][1] for t in both}
same_move = {w: round(sum(weight[t] * cut[w, t][0] / cut[w, t][1] for t in both) / sum(weight.values()), 3) for w in (ends, inside)}
print(json.dumps(dict(n=n, games=GAMES, node_share=m(node_share), placement_share=m(place_share),
                      cases={k: len(v) for k, v in place_share.items()},
                      keeps_win={w: [round(a / b, 3), b] for w, (a, b) in total.items()}, keeps_win_at_equal_move=same_move)))
