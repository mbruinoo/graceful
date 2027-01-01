# figures/one_leaf.png : the 6-node tree with no graceful labelling having v on 0, and the same tree with one leaf at v.
# Both facts are re-checked here by trying every labelling.
import itertools, os
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc, Circle

E = [("v","p"), ("p","q"), ("p","r"), ("v","s"), ("s","t")]
POS = {"v":(0,1), "p":(-1,.2), "q":(-1.5,-.7), "r":(-.5,-.7), "s":(1,.2), "t":(1,-.7), "z":(0,2)}
COL = {"v":"#d1495b", "z":"#2e86ab"}

def graceful(E, root="v"):
    nodes = sorted({x for e in E for x in e} - {root})
    m = len(E)
    for perm in itertools.permutations(range(1, m+1)):
        f = dict(zip(nodes, perm)); f[root] = 0
        if len({abs(f[x]-f[y]) for x, y in E}) == m: return f
    return None

assert graceful(E) is None
E2 = E + [("v","z")]
f = graceful(E2); assert f
assert sorted(f.values()) == list(range(7)) and sorted(abs(f[x]-f[y]) for x, y in E2) == list(range(1,7))

def tree(ax, E, lab, title):
    for x, y in E:
        ax.plot(*zip(POS[x], POS[y]), color=COL["z"] if "z" in (x,y) else "#444", lw=2, zorder=1)
    for n in {x for e in E for x in e}:
        ax.add_patch(Circle(POS[n], .2, fc=COL.get(n, "white"), ec="#222", lw=1.5, zorder=2))
        ax.text(*POS[n], str(lab[n]), ha="center", va="center", fontsize=12, zorder=3, color="white" if n in COL else "black")
    ax.set_title(title, fontsize=11)
    ax.set_xlim(-2.1, 2.1); ax.set_ylim(-1.1, 2.4); ax.set_aspect("equal"); ax.axis("off")

fig = plt.figure(figsize=(10, 7))
g = fig.add_gridspec(2, 2, height_ratios=[1.3, 1])
tree(fig.add_subplot(g[0,0]), E, {n: ("v" if n == "v" else "") for n in POS},
     "6 nodes. No graceful labelling has v on 0\n(all 120 ways tried)")
tree(fig.add_subplot(g[0,1]), E2, f, "one new leaf at v (blue). v is on 0 (red),\nedge lengths 1 to 6, each once")
ax = fig.add_subplot(g[1,:])
ax.plot([-.3, 6.3], [0, 0], color="#888", lw=1)
for x, y in E2:
    a, b = sorted((f[x], f[y])); new = "z" in (x,y)
    ax.add_patch(Arc(((a+b)/2, 0), b-a, b-a, theta1=0, theta2=180, ec=COL["z"] if new else "#444", lw=2))
    ax.text((a+b)/2, (b-a)/2 + .05, str(b-a), ha="center", va="bottom", fontsize=10, color=COL["z"] if new else "#444")
inv = {k: n for n, k in f.items()}
for k in range(7):
    ax.add_patch(Circle((k, 0), .17, fc=COL.get(inv[k], "white"), ec="#222", lw=1.5, zorder=3))
    ax.text(k, 0, str(k), ha="center", va="center", fontsize=11, zorder=4, color="white" if inv[k] in COL else "black")
ax.set_xlim(-.5, 6.5); ax.set_ylim(-.4, 3.5); ax.set_aspect("equal"); ax.axis("off")
ax.set_title("its linear diagram", fontsize=11)
fig.tight_layout()
fig.savefig(os.path.join(os.path.dirname(__file__), "..", "..", "figures", "one_leaf.png"), dpi=130)
print(f)
