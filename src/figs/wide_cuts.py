"""Figure for notes/proofs/wide_24dec.md: a cut that fails because the left piece has no usable bare node, and the one that works."""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
w = "11111111110111010110111"; L = len(w); v = 16
E = {i for i in range(1, L + 1) if i % 2 == 1}          # E = odd steps
cur = best = 0
for i in range(2, L):                                    # condition 2 of the theorem
    if w[i-1] == '0': cur = max(0, cur) + (-1 if i in E else 1); best = max(best, cur)
assert best <= 1 and "000" not in w
blue, red, grey = "#2b6cb0", "#c05621", "#888888"
def cnt(lo, hi, side):  # nodes on the side of step parity `side` (True = E)
    return sum((i in E) == side for i in range(lo, hi+1)) + sum(w[i-1] == '1' and (i in E) != side for i in range(lo, hi+1))
fig, ax = plt.subplots(2, 1, figsize=(12.5, 6.4), gridspec_kw=dict(hspace=.35))
def draw(a, cut, title, note):
    for i in range(1, L): a.plot([i, i+1], [0, 0], color=grey if i != cut else "white", lw=2, zorder=1)
    for i in range(1, L+1):
        c = blue if i in E else red
        if w[i-1] == '1':
            a.plot([i, i], [0, .8], color=grey, lw=1.5, zorder=1); a.scatter([i], [.8], s=60, color=red if i in E else blue, zorder=2)
        a.scatter([i], [0], s=110, color=c if w[i-1] == '1' else "white", edgecolors=c, linewidths=2.2, zorder=3)
        a.text(i, -.55, str(i), ha="center", fontsize=8, color=grey)
    a.plot([cut+.5]*2, [-.9, 1.25], color="black", ls="--", lw=1.6)
    a.scatter([v], [0], s=330, facecolors="none", edgecolors="black", linewidths=2, zorder=4); a.text(v, -1.05, "v", ha="center", fontsize=13)
    a.text((1+cut)/2, 1.2, "left piece (goes outside)", ha="center", fontsize=11); a.text((cut+1+L)/2, 1.2, "right piece with v (goes inside)", ha="center", fontsize=11)
    a.set_title(title, fontsize=12, loc="left"); a.text(1, -1.75, note, fontsize=10.5); a.set_xlim(.3, L+.7); a.set_ylim(-1.9, 1.6); a.axis("off")
n = lambda c: (cnt(1, c, False), cnt(c+1, L, False))
draw(ax[0], 11, "The cut nearest the middle, seen from v's side (red): %d red nodes on the left, %d on the right" % n(11), "Not usable: the last node of the left piece is bare, and the left piece has no other bare node. So nothing in it can mend a sum that is wrong mod 2.")
draw(ax[1], 9, "Two steps back: %d red nodes on the left, %d on the right" % n(9), "Usable: the left piece has a leaf at every spine node, and the right piece keeps the bare node 11.")
fig.savefig("figures/wide_cuts.png", dpi=130, bbox_inches="tight"); print(n(11), n(9))
