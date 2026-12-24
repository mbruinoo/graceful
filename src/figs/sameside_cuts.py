"""Figure for notes/proofs/sameside_24dec.md: where a caterpillar with all bare spine nodes on one side is cut."""
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
w = "1101011101110111010111011"; L = len(w); E = {i for i in range(1, L + 1) if i % 2 == 1}
fig, ax = plt.subplots(2, 1, figsize=(12.5, 6.2), gridspec_kw=dict(hspace=.35))
blue, red, grey = "#2b6cb0", "#c05621", "#888888"
def draw(a, v, cut, title, note):
    for i in range(1, L): a.plot([i, i + 1], [0, 0], color=grey if i != cut else "white", lw=2, zorder=1)
    for i in range(1, L + 1):
        c = blue if i in E else red
        if w[i - 1] == '1':
            a.plot([i, i], [0, .8], color=grey, lw=1.5, zorder=1); a.scatter([i], [.8], s=60, color=red if i in E else blue, zorder=2)
        a.scatter([i], [0], s=110, color=c if w[i - 1] == '1' else "white", edgecolors=c, linewidths=2.2, zorder=3)
        a.text(i, -.55, str(i), ha="center", fontsize=8, color=grey)
    a.plot([cut + .5] * 2, [-.9, 1.25], color="black", ls="--", lw=1.6)
    a.scatter([v], [0], s=330, facecolors="none", edgecolors="black", linewidths=2, zorder=4); a.text(v, -1.05, "v", ha="center", fontsize=13)
    a.text((1 + cut) / 2, 1.2, "left piece (goes outside)", ha="center", fontsize=11); a.text((cut + 1 + L) / 2, 1.2, "right piece with v (goes inside)", ha="center", fontsize=11)
    a.set_title(title, fontsize=12, loc="left"); a.text(1, -1.6, note, fontsize=10.5); a.set_xlim(.3, L + .7); a.set_ylim(-1.75, 1.6); a.axis("off")
assert all(w[i - 1] == '1' for i in range(2, L) if i not in E)
draw(ax[0], 17, 11, "The usual cut: right after the last blue spine node before the middle", "Blue and red are the two sides. All bare spine nodes (hollow) are blue. The cut comes after a blue spine node, so the node after it always carries a leaf.")
draw(ax[1], 14, 11, "v next to the middle: step back one more blue spine node", "The blue spine node just before v is too close to be cut after. The next one back still leaves the two pieces close enough in size.")
fig.savefig("figures/sameside_cuts.png", dpi=130, bbox_inches="tight")
