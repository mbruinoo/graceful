"""Open a game (by the model of log F, or by random never-dead moves), then hand the position with r lengths left to the exact
search (finish.cpp). python3 opening.py n model|random seconds out.jsonl
One opening per tree; all r are read off the same game. r = n-1 is the search alone (every start node shares the time limit)."""
import sys, json, random, subprocess, time, os
from common import *
from play_count import PLAYERS, play

n, who, sec, out = int(sys.argv[1]), sys.argv[2], float(sys.argv[3]), sys.argv[4]
GRID = [r for r in (2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24, 28, 32, 36, 40, 44, 48, 52, 56, 60, 68, 76, 84, 92) if r < n - 1]
proc = subprocess.Popen([os.path.join(HERE, "finish")], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)


def ask(t, pos, limit):
    used = [v for v in range(n) if pos[0] >> v & 1]
    w = " ".join(f"{x} {len(br)} " + " ".join(canon(t, c) for c in br) for x, br in pos[1])
    proc.stdin.write(f"{n} {limit} {len(used)} {' '.join(map(str, used))} {len(pos[1])} {w}\n")
    proc.stdin.flush()
    return proc.stdout.readline().strip()


games = []
rng = random.Random(1)
for kind, trees in test_trees(n):
    for i, t in enumerate(trees):
        won, trail, v = play(PLAYERS["model_log" if who == "model" else "blind"], t, n, None, rng)
        games.append((kind, i, t, {n - bin(p[0]).count("1"): p for p, _ in trail}))
if os.environ.get("R"):
    GRID = [int(x) for x in os.environ["R"].split(",")]
dry, best = 0, -10 ** 9 if os.environ.get("R") else 0
with open(out, "w") as f:
    for r in GRID:
        t0, res = time.time(), []
        for kind, i, t, at in games:
            # a game that stopped before r lengths were left is a dead position: nothing finishes it
            a = ask(t, at[r], sec) if r in at else "0"
            res.append((kind, a))
        row = dict(n=n, who=who, r=r, seconds=sec, died=sum(r not in g[3] for g in games),
                   **{f"{k}_{a}": sum(x == (k, a) for x in res) for k in ("random", "awkward") for a in "10T"})
        found = row["random_1"] + row["awkward_1"]
        f.write(json.dumps(row) + "\n")
        f.flush()
        best = max(best, found)
        dry = dry + 1 if found < best - 5 or (found >= 70) else 0
        if dry >= 3 and not os.environ.get("R"):
            break
