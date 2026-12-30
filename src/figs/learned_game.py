"""figures/learned_game.png: one game of the learned player on a 25-node tree, the first tree of play.py's random list.
The script re-checks every edge and finds, by a full search on this tree, the first move after which it cannot be finished."""
import os, sys, random, math
from functools import lru_cache
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc, Rectangle
import torch

here = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "learned")
sys.path.insert(0, here)
from model import Net, runs_of, dead
from play import Player, Tree, random_tree

torch.set_num_threads(1)
n = 25
net = Net(128, 2)
net.load_state_dict(torch.load(os.path.join(here, "player128.pt")))
net.eval()
player = Player(net, random.Random(0))
tree = Tree(random_tree(n, random.Random(n)))


def canon(b):
    return "(" + "".join(sorted(canon(c) for c in tree.kids(b))) + ")"


@lru_cache(None)
def completable(used, l, waiting):
    """full knowledge of the tree: can the rest be placed, longest length first, at most 3 blocks of unused numbers?"""
    if not waiting:
        return True
    if dead(n, l, used, [(x,) for x, _ in waiting]):
        return False
    for i, (x, kids) in enumerate(waiting):
        rest = waiting[:i] + waiting[i + 1:]
        for j, c in enumerate(kids):
            if j and kids[j - 1] == c:
                continue
            for y in (x - l, x + l):
                if not 0 <= y < n or used >> y & 1 or len(runs_of(n, used | 1 << y)) > 3:
                    continue
                new = list(rest)
                if len(kids) > 1:
                    new.append((x, kids[:j] + kids[j + 1:]))
                if c:
                    new.append((y, c))
                if completable(used | 1 << y, l - 1, tuple(sorted(new))):
                    return True
    return False


def shape(t):
    """a branch as the sorted tuple of its branches"""
    return tuple(sorted(shape(c) for c in tree.kids(t)))


def full(waiting):
    return tuple(sorted((x, tuple(sorted(shape(c) for c in (what if shown else tree.kids(what))))) for x, shown, what in waiting))


roots = [(v, -1) for v in range(n)]
first = player.scores([tree.state(n, n - 1, 1, [(0, False, r)]) for r in roots])
root = roots[max(range(n), key=lambda i: first[i])]
l, used, waiting = n - 1, 1, [(0, False, root)]
alive = completable(1, l, full(waiting))
steps, lost_at = [], None
while waiting:
    pick = player.scores([tree.state(n, l, used, waiting, i) for i in range(len(waiting))])
    i = max(range(len(waiting)), key=lambda k: pick[k])
    moves = player.moves(tree, n, l, used, waiting, i)
    if not moves:
        break
    val = [30.0 if not new else player.scores([tree.state(n, l - 1, u, new)])[0] for u, new in moves]
    k = max(range(len(moves)), key=lambda j: val[j])
    u, new = moves[k]
    y = next(v for v in range(n) if (u ^ used) >> v & 1)
    x = waiting[i][0]
    assert abs(x - y) == l and not used >> y & 1
    used, waiting, l = u, new, l - 1
    ok = completable(used, l, full(waiting))
    steps.append(dict(used=used, edge=(x, y), sure=1 / (1 + math.exp(-val[k])), choice=len(moves) > 1 or len(pick) > 1, waiting=[w[0] for w in waiting]))
    if alive and not ok and lost_at is None:
        lost_at = len(steps) - 1
    alive = ok

lengths = [abs(a - b) for s in steps for a, b in [s["edge"]]]
assert lengths == list(range(n - 1, n - 1 - len(steps), -1))
finished = len(steps) == n - 1
if finished:
    assert used == (1 << n) - 1
withchoice = [i for i, s in enumerate(steps) if s["choice"]]
surest = max(withchoice, key=lambda i: steps[i]["sure"])
least = min(withchoice, key=lambda i: steps[i]["sure"])
print("finished" if finished else f"stuck after {len(steps)} of {n-1} edges", "lost at move", None if lost_at is None else lost_at + 1,
      "surest", surest + 1, round(steps[surest]["sure"], 3), "least", least + 1, round(steps[least]["sure"], 3))

rows = len(steps)
fig, ax = plt.subplots(figsize=(8, 0.62 * rows + 2.2))
for r, s in enumerate(steps):
    y0 = -r * 1.7
    red = lost_at is not None and r == lost_at
    if red:
        ax.add_patch(Rectangle((-7.6, y0 - 0.65), n + 7.4, 1.6, fc="#fbe3df", ec="none"))
    for v in range(n):
        inuse = s["used"] >> v & 1
        ax.add_patch(Rectangle((v - 0.42, y0 - 0.3), 0.84, 0.6, fc="#9bbbd9" if inuse else "white", ec="#999", lw=0.6))
        ax.text(v, y0, str(v), ha="center", va="center", fontsize=6.5)
    for a, b in runs_of(n, s["used"]):
        ax.add_patch(Rectangle((a - 0.48, y0 - 0.38), b - a + 0.96, 0.76, fc="none", ec="#c2571a", lw=1.5))
    a, b = sorted(s["edge"])
    ax.add_patch(Arc(((a + b) / 2, y0 + 0.3), b - a, 0.95, theta1=0, theta2=180, lw=1.2))
    for v in s["waiting"]:
        ax.plot(v, y0 - 0.55, "^", color="#1f6fb2", ms=4)
    note = f"length {b - a}: {100 * s['sure']:.0f}%"
    mark = " SUREST" if r == surest else (" LEAST SURE" if r == least else "")
    ax.text(-0.8, y0 + 0.12, note, ha="right", va="center", fontsize=9)
    if mark or red:
        ax.text(-0.8, y0 - 0.45, ("LOST HERE" if red else "") + mark, ha="right", va="center", fontsize=8.5, fontweight="bold",
                color="#b0281a" if red else "#2d6a2d")
end = "finished the whole tree" if finished else f"got stuck with {n - 1 - len(steps)} of {n - 1} edges still to place"
ax.set_title(f"The learned player on a tree of {n} nodes: it {end}.\n"
             "Top to bottom, longest edge first. Orange boxes: blocks of unused numbers.\n"
             "Triangles: nodes still waiting. %: the model's own odds, after the move,\nthat the tree can still be finished. Red: the first move after which it could not.", fontsize=10.5)
ax.set_xlim(-7.6, n - 0.4)
ax.set_ylim(-1.7 * rows + 0.6, 1.1)
ax.axis("off")
fig.savefig("figures/learned_game.png", dpi=170, bbox_inches="tight")
