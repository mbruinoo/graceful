# The step of CLIMB.md section 3 on a real case: centre numbered 0, branches nested, centre edges on unused lengths.
import sys, os, itertools
os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../blurred/climb")); sys.path.insert(0, ".")
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
import climb as C
cherry, path, four = ((), ()), (((),),), ((((),),),)
par = []; branches = []
for shape in (cherry, cherry, path, four):
    names = []
    def add(s, up):
        par.append(up); me = len(par); names.append(me)
        for c in s: add(c, me)
    add(shape, 0); branches.append((shape, names))
lab = C.H_number(branches); lab[0] = 0
n = len(par)+1
C.lengths(par, [lab[i] for i in range(n)])
colours = ["#1b7837", "#762a83", "#2166ac", "#e08214"]
order = sorted(range(len(branches)), key=lambda i: C.CLASSES.index(C.wbl(branches[i][0])))
of = {v: i for i, (_, names) in enumerate(branches) for v in names}
fig, ax = plt.subplots(figsize=(12, 5.2))
seen = [abs(lab[i]-lab[par[i-1]]) for i in range(1, n)]
for i in range(1, n):
    u, v = sorted((lab[i], lab[par[i-1]])); c = colours[of[i]]
    ax.add_patch(Arc(((u+v)/2, 0), v-u, v-u, theta1=0, theta2=180, color=c, lw=2, ls="--" if par[i-1] == 0 else "-"))
    ax.text((u+v)/2, (v-u)/2+.1, str(v-u), ha="center", fontsize=9, color=c)
for v in range(n):
    ax.plot(lab[v], 0, "o", ms=13, color="black" if v == 0 else colours[of[v]])
    ax.text(lab[v], -.75, str(lab[v]), ha="center", fontsize=10)
ax.set_xlim(-1, n); ax.set_ylim(-1.4, n/2+.8); ax.set_aspect("equal"); ax.axis("off")
ax.set_title("%d nodes, %d different lengths. Solid: inside a branch. Dashed: to the centre (number 0)." % (n, len(set(seen))), fontsize=12)
os.makedirs("../../../figures", exist_ok=True)
fig.savefig("../../../figures/climb_ten_thirteenths.png", dpi=170, bbox_inches="tight")
print(n, len(set(seen)), sorted(seen))
