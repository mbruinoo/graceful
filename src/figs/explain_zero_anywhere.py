#!/usr/bin/env python3
"""figures/explain/10_you_choose_zero.gif: you choose the node that gets 0.
One tree of 12 nodes with four nodes that are not leaves; each in turn gets 0.
Then two stars with 12 nodes, whose middle can never get 0 (all labellings tried).
Numbers are 0..11. Run: python3 src/figs/explain_zero_anywhere.py"""
import io, os
from itertools import combinations
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
from PIL import Image

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../figures/explain/10_you_choose_zero.gif")
INK, GREY, PICK, RED = "#222222", "#9a9a9a", "#e8590c", "#c92a2a"
COL = ["#1f77b4", "#2ca02c", "#9467bd", "#8c564b", "#e377c2", "#17a2b8",
       "#bcbd22", "#d62728", "#ff9f1c", "#3949ab", "#5d6d7e"]  # one colour per length 1..11
N = 12

TREE = dict(A=(0, 0), B=(1.2, 0), C=(2.6, 0), D=(4, 0), E=(5.2, 0), H=(.7, 1), I=(1.7, 1),
            F=(2.6, -1), G=(2.6, -2), J=(3.5, 1), K=(4.5, 1), L=(3.6, -1.5))
EDGES = "AB BC CD DE BH BI CF FG DJ DK FL".split()
CHOICES = "BCDF"

STARS = dict(u=(1, 0), v=(2.6, 0), w=(4.2, 0), a=(0, .9), b=(-.3, .3), c=(-.3, -.5), d=(0, -1.1),
             p=(5.2, 1.1), q=(5.6, .5), r=(5.7, -.2), s=(5.5, -.9), t=(5, -1.5))
SEDGES = "uv vw ua ub uc ud wp wq wr ws wt".split()


def graceful(edges, f):
    return (sorted(f.values()) == list(range(N))
            and sorted(abs(f[a]-f[b]) for a, b in edges) == list(range(1, N)))


def find(nodes, edges, zero):
    """Backtracking: a graceful labelling with 0 on `zero`, longest length first."""
    f, used = {zero: 0}, {0}

    def go(length):
        if length == 0:
            return True
        for x, y in edges:
            for a, b in ((x, y), (y, x)):
                if a in f and b not in f:
                    for val in (f[a]-length, f[a]+length):
                        if 0 <= val < N and val not in used:
                            f[b] = val; used.add(val)
                            # every edge now fully numbered must have a length not yet used
                            done = [abs(f[s]-f[t]) for s, t in edges if s in f and t in f]
                            if len(done) == len(set(done)) and go(next_missing(done)):
                                return True
                            del f[b]; used.discard(val)
        return False

    def next_missing(done):
        return max((d for d in range(1, N) if d not in done), default=0)

    assert set(nodes) == {n for e in edges for n in e}
    return dict(f) if go(N-1) else None


def two_stars_all():
    """Every labelling with v = 0 (leaves of one star may be swapped, so only their sets matter)."""
    tried = good = 0
    for u in range(1, N):
        for w in range(1, N):
            if u == w:
                continue
            rest = [x for x in range(1, N) if x not in (u, w)]
            for left in combinations(rest, 4):
                right = [x for x in rest if x not in left]
                lengths = [u, w] + [abs(u-x) for x in left] + [abs(w-x) for x in right]
                tried += 1
                good += sorted(lengths) == list(range(1, N))
    return tried, good


def draw(pos, edges, zero, f, title, note, colour=PICK):
    fig, (ax, bx) = plt.subplots(2, 1, figsize=(7.6, 6.6), dpi=100, gridspec_kw=dict(height_ratios=[1.15, 1]))
    fig.subplots_adjust(left=.02, right=.98, top=.91, bottom=.07, hspace=.05)
    fig.suptitle(title, fontsize=17, color=INK)
    for x, y in edges:
        c = COL[abs(f[x]-f[y])-1] if f else GREY
        ax.plot(*zip(pos[x], pos[y]), color=c, lw=3.5, zorder=1)
    for n, (x, y) in pos.items():
        chosen = n == zero
        ax.plot(x, y, "o", ms=27, mfc=colour if chosen else "white", mec=colour if chosen else INK, mew=2, zorder=2)
        label = str(f[n]) if f else ("0" if chosen and colour == PICK else "")
        if chosen and colour == RED:
            label = "✕"
        ax.text(x, y, label, ha="center", va="center", fontsize=13, zorder=3,
                color="white" if chosen else INK, fontweight="bold" if chosen else "normal")
    xs, ys = [p[0] for p in pos.values()], [p[1] for p in pos.values()]
    ax.set_xlim((min(xs)+max(xs))/2-4, (min(xs)+max(xs))/2+4); ax.set_ylim(min(ys)-.45, max(ys)+.45)
    ax.axis("off")
    bx.plot([0, N-1], [0, 0], color=GREY, lw=1, zorder=0)
    if f:
        for x, y in edges:
            a, b = sorted((f[x], f[y]))
            bx.add_patch(Arc(((a+b)/2, 0), b-a, b-a, theta1=0, theta2=180, color=COL[b-a-1], lw=2.5))
    for i in range(N):
        chosen = i == 0 and f is not None
        bx.plot(i, 0, "o", ms=20, mfc=colour if chosen else "white", mec=colour if chosen else INK, mew=1.5, zorder=2)
        bx.text(i, 0, str(i), ha="center", va="center", fontsize=11, zorder=3, color="white" if chosen else INK)
    bx.set_xlim(-.7, N-.3); bx.set_ylim(-.8, 6); bx.set_aspect("equal"); bx.axis("off")
    fig.text(.5, .025, note, ha="center", fontsize=13.5, color=INK)
    buf = io.BytesIO(); fig.savefig(buf, format="png", facecolor="white"); plt.close(fig); buf.seek(0)
    return Image.open(buf).convert("RGB")


def main():
    leaves = {n for n in TREE if sum(n in e for e in EDGES) == 1}
    assert len(TREE) == N and len(EDGES) == N-1 and set(CHOICES) == set(TREE)-leaves
    frames, times = [], []
    for k, z in enumerate(CHOICES, 1):
        f = find(TREE, EDGES, z)
        assert f and f[z] == 0 and graceful(EDGES, f)
        print(z, f)
        frames.append(draw(TREE, EDGES, z, None, f"Choice {k} of 4: you put 0 on the orange node", "Can the other numbers be filled in?"))
        frames.append(draw(TREE, EDGES, z, f, f"Choice {k} of 4: yes", "Graceful: one arc of every length, 1 to 11."))
        times += [1300, 3000]
    assert len(STARS) == N and len(SEDGES) == N-1
    tried, good = two_stars_all()
    assert good == 0 and find(STARS, SEDGES, "v") is None
    for z in "uw":                                  # the other two inner nodes can
        assert graceful(SEDGES, find(STARS, SEDGES, z))
    print("two stars, v = 0:", tried, "cases,", good, "graceful")
    frames.append(draw(STARS, SEDGES, "v", None, "A small exception: the middle of two stars",
                       f"It can never be 0: a computer tried all {tried:,} ways.\n(Ways that only swap leaves of one star are counted once.)", RED))
    times.append(5000)
    pal = [im.convert("P", palette=Image.ADAPTIVE, colors=64) for im in frames]
    pal[0].save(OUT, save_all=True, append_images=pal[1:], duration=times, loop=0, optimize=True)
    print(os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
