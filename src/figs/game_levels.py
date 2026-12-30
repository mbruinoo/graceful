"""figures/game_levels.png: what the player knows at each depth, and the first tree lost at depth 2 and depth 3 (src/rulebook/game.cpp)."""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt

def parse(s):
    stack, root = [], None
    for ch in s:
        if ch == "(":
            node = []
            if stack:
                stack[-1].append(node)
            else:
                root = node
            stack.append(node)
        else:
            stack.pop()
    return root

def draw(a, t, title):
    x = [0]
    def go(v, d):
        kids = [go(w, d + 1) for w in v]
        if kids:
            p = (sum(k[0] for k in kids) / len(kids), -d)
        else:
            p = (x[0], -d); x[0] += 1
        for k in kids:
            a.plot([p[0], k[0]], [p[1], k[1]], color="#555555", lw=1.6, zorder=1)
        a.scatter(*p, s=120, color="white", edgecolor="black", zorder=2)
        return p
    go(t, 0); a.set_title(title, fontsize=10); a.axis("off")

fig, ax = plt.subplots(1, 2, figsize=(11, 3.8))
draw(ax[0], parse("((()()()())(()()()()))"), "knowing two levels: first lost at 11 nodes")
draw(ax[1], parse("(((()()()()()()))()()()()()()())"), "knowing three levels (with the block limits): first lost at 16 nodes")
fig.suptitle("The building game: you see only the sizes of each unbuilt branch, a few levels down", fontsize=11)
fig.tight_layout(); fig.savefig("figures/game_levels.png", dpi=170)
