"""figures/disc_play.png: one real play of the longest-first game with the short note (depth 2, stems, names).
The player sees only the note; the tree answers each question. python3 src/figs/disc_play.py"""
import os, sys
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc, Rectangle

os.environ["STEM"] = os.environ["KIND"] = "1"
here = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "rulebook")
src = open(os.path.join(here, "disc_check.py")).read()
src = src[:src.index("def neighbours(t):")].replace("__file__", repr(os.path.join(here, "disc_check.py")))
sys.argv = ["x", "2", "13"]
exec(src)

star = ((),) * 3
tree = (star, star, star)          # 13 nodes: three 3-leaf stars on one node

def d(t):
    return describe(t, depth)

def key(waiting):
    return tuple(sorted(((x, s, w) for x, s, w, _ in waiting), key=repr))

def solve():
    for r in range(n):
        if win(frozenset([r]), n - 1, ((r, False, d(tree)),)):
            break
    else:
        raise SystemExit("no win from this start")
    used, length = {r}, n - 1
    waiting = [(r, False, d(tree), tree)]     # number, shown?, note or children notes, real branch(es)
    steps = [(set(used), None, [(r, False)])]
    while waiting:
        found = False
        for i, (x, shown, what, real) in enumerate(waiting):
            rest = waiting[:i] + waiting[i + 1:]
            kids = list(real)                 # real children still to place
            for j, c in enumerate(kids):
                for y in (x - length, x + length):
                    if found or not 0 <= y < n or y in used or runs(frozenset(range(n)) - used - {y}) > 3:
                        continue
                    more = kids[:j] + kids[j + 1:]
                    new = list(rest)
                    if more:
                        new.append((x, True, tuple(sorted(map(d, more), key=repr)), tuple(more)))
                    if len(c):
                        new.append((y, False, d(c), c))
                    if win(frozenset(used | {y}), length - 1, key(new)):
                        used.add(y)
                        waiting = new
                        steps.append((set(used), (x, y), [(a, s) for a, s, _, _ in new]))
                        length -= 1
                        found = True
                if found:
                    break
            if found:
                break
        assert found, "stuck"
    return steps

steps = solve()
m = len(steps) - 1
assert sorted(abs(a - b) for _, e, _ in steps if e for a, b in [e]) == list(range(1, n))
fig, ax = plt.subplots(figsize=(8.5, 0.95 * len(steps)))
edges = []
for row, (used, e, waiting) in enumerate(steps):
    y0 = -row * 1.6
    if e:
        edges.append(e)
    for v in range(n):
        ax.add_patch(Rectangle((v - 0.4, y0 - 0.25), 0.8, 0.5, fc="#9bbbd9" if v in used else "white", ec="#999"))
        ax.text(v, y0, str(v), ha="center", va="center", fontsize=8)
    free = [v for v in range(n) if v not in used]
    for v in free:                        # box each run of free numbers
        if v - 1 not in free:
            w = v
            while w + 1 in free:
                w += 1
            ax.add_patch(Rectangle((v - 0.47, y0 - 0.34), w - v + 0.94, 0.68, fc="none", ec="#c2571a", lw=1.6))
    if e:
        a, b = sorted(e)
        ax.add_patch(Arc(((a + b) / 2, y0 + 0.25), b - a, 0.85, theta1=0, theta2=180, color="black", lw=1.3))
    for x, shown in waiting:
        ax.plot(x, y0 - 0.47, "^", color="#c2571a" if shown else "#1f6fb2", ms=6)
    label = "start" if not e else f"edge of length {abs(e[0]-e[1])}"
    ax.text(-0.8, y0, label, ha="right", va="center", fontsize=9)
ax.set_title("Three 3-leaf stars on one node (13 nodes), longest length first\n"
             "boxes: runs of free numbers (never more than 3). triangles: waiting nodes, orange = half finished",
             fontsize=10)
ax.set_xlim(-4.5, n - 0.3)
ax.set_ylim(-1.6 * m - 0.9, 1.0)
ax.axis("off")
fig.savefig("figures/disc_play.png", dpi=150, bbox_inches="tight")
print("ok", m)
