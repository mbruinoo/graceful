"""figures/blurred_c3.png: a real tree of 12 nodes numbered 0..11 with exactly 3 edges in each block of
lengths 1-3, 4-6, 7-9 (the last block, 10-11, holds 2), and lengths that are not all different."""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
import itertools, random

# a tree with at most 3 edges at a node
E = [(0,1),(1,2),(2,3),(3,4),(4,5),(1,6),(2,7),(7,8),(4,9),(9,10),(9,11)]
def blocks(f): return sorted((abs(f[u]-f[v])-1)//3 for u,v in E)
want = [0,0,0,1,1,1,2,2,2,3,3]
rng = random.Random(5); f = list(range(12))
while True:
    rng.shuffle(f)
    L = [abs(f[u]-f[v]) for u,v in E]
    if blocks(f) == want and len(set(L)) == 8: break
L = sorted(abs(f[u]-f[v]) for u,v in E)
print("numbers", f, "lengths", L)
col = ["#2a78d6", "#eb6834", "#1baf7a", "#4a3aa7"]
fig, ax = plt.subplots(figsize=(10, 5.2))
ax.plot([-0.5, 11.5], [0, 0], color="#999", lw=1)
for u,v in E:
    a,b = sorted((f[u],f[v])); d = b-a; c = col[(d-1)//3]
    ax.add_patch(Arc(((a+b)/2, 0), d, d, theta1=0, theta2=180, color=c, lw=2))
    ax.text((a+b)/2, d/2+0.08, str(d), ha="center", va="bottom", color=c, fontsize=11)
for x in range(12):
    ax.plot(x, 0, "o", ms=17, mfc="white", mec="#222"); ax.text(x, 0, str(x), ha="center", va="center", fontsize=9)
for j,(t,k) in enumerate([("lengths 1-3",3),("lengths 4-6",3),("lengths 7-9",3),("lengths 10-11",2)]):
    ax.text(j*3.1, -1.15, f"{t}: {k} edges", color=col[j], fontsize=11)
rep = sorted({x for x in L if L.count(x) > 1})
ax.set_title(f"C = 3: every block of lengths is full, though length(s) {', '.join(map(str,rep))} repeat (so this is not graceful)", fontsize=11)
ax.set_xlim(-0.7, 11.7); ax.set_ylim(-1.5, 6.3); ax.set_aspect("equal"); ax.axis("off")
plt.savefig("../../figures/blurred_c3.png", dpi=150, bbox_inches="tight")
