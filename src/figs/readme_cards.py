"""Two 4:3 cards for the front page (draft for the author's review).
  figures/card_sequence.png : OEIS A373721, published terms and the terms found here
  figures/card_moves.gif    : one edge at a time is lifted and put down elsewhere at the same length
Run: python3 src/figs/readme_cards.py
"""
import random, math
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
from PIL import Image
import io

INK, AMBER, TEAL, GREY, BG = "#1f2937", "#c2410c", "#0f766e", "#9ca3af", "#ffffff"
W, H, DPI = 9.6, 7.2, 100          # 960 x 720, 4:3

# ---------- card 1: the sequence ----------
OLD = [0, 0, 0, 0, 0, 0, 1, 1, 3, 3, 4, 5, 9, 9, 14]
NEW = [16, 19, 19, 26, 26, 34, 34, 39, 43, 53, 53]      # a(15..25), oeis/A373721/a373721_summary.txt

def card_sequence():
    fig = plt.figure(figsize=(W, H), dpi=DPI, facecolor=BG)
    ax = fig.add_axes([0, 0, 1, 1]); ax.axis("off"); ax.set_xlim(0, 1); ax.set_ylim(0, 1)
    ax.text(0.5, 0.86, "A373721", ha="center", va="center", fontsize=30, color=GREY, family="DejaVu Sans Mono")
    def row(vals, y, color, size):
        ax.text(0.5, y, ",  ".join(map(str, vals)), ha="center", va="center", fontsize=size, color=color,
                family="DejaVu Sans Mono", weight="bold")
    row(OLD[:8], 0.66, INK, 34); row(OLD[8:], 0.54, INK, 34)
    row(NEW[:6], 0.34, AMBER, 34); row(NEW[6:], 0.22, AMBER, 34)
    ax.plot([0.12, 0.88], [0.45, 0.45], color="#e5e7eb", lw=2)
    fig.savefig("figures/card_sequence.png", facecolor=BG); plt.close(fig)

# ---------- card 2: moves ----------
N = 9
def is_tree(edges):
    par = list(range(N))
    def f(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    for a, b in edges:
        ra, rb = f(a), f(b)
        if ra == rb: return False
        par[ra] = rb
    return len(edges) == N - 1

def zigzag():                         # the path 0, 8, 1, 7, 2, 6, 3, 5, 4
    order, lo, hi = [], 0, N - 1
    while lo <= hi:
        order.append(lo); lo += 1
        if lo <= hi: order.append(hi); hi -= 1
    return {abs(a - b): (min(a, b), max(a, b)) for a, b in zip(order, order[1:])}

def walk(steps, seed):
    rng = random.Random(seed); pl = zigzag(); out = []; last = None
    for _ in range(steps):
        cands = []
        for L, (a, b) in pl.items():
            if L == last: continue
            for a2 in range(0, N - L):
                if a2 == a: continue
                q = dict(pl); q[L] = (a2, a2 + L)
                if is_tree(list(q.values())): cands.append((L, a2))
        L, a2 = rng.choice(cands); out.append((dict(pl), L, a2)); pl = dict(pl); pl[L] = (a2, a2 + L); last = L
    return out, pl

def draw(pl, moving=None, pos=None, lift=0.0, done=False):
    fig = plt.figure(figsize=(W, H), dpi=DPI, facecolor=BG)
    ax = fig.add_axes([0, 0, 1, 1]); ax.axis("off"); ax.set_aspect("equal")
    ax.set_xlim(-1.2, N + 0.2); ax.set_ylim(-2.3, (N + 1.4) * 0.75 - 2.3)
    ax.plot([-0.5, N - 0.5], [0, 0], color=GREY, lw=1.5, zorder=1)
    for L, (a, b) in sorted(pl.items(), reverse=True):
        col, lw, x0, dy = INK, 2.6, a, 0.0
        if L == moving:
            col, lw, x0, dy = (TEAL if done else AMBER), 4.2, pos, lift
        ax.add_patch(Arc((x0 + L / 2, dy), L, L * 0.95 + 0.25, theta1=0, theta2=180, color=col, lw=lw, zorder=3 if L == moving else 2))
    for i in range(N):
        ax.add_patch(plt.Circle((i, 0), 0.27, fc=BG, ec=INK, lw=2.2, zorder=5))
        ax.text(i, 0, str(i), ha="center", va="center", fontsize=17, color=INK, zorder=6)
    buf = io.BytesIO(); fig.savefig(buf, format="png", facecolor=BG); plt.close(fig); buf.seek(0)
    return Image.open(buf).convert("RGB")

def card_moves():
    steps, _ = walk(6, seed=11)
    frames, dur = [], []
    def add(im, ms): frames.append(im); dur.append(ms)
    for pl, L, a2 in steps:
        a = pl[L][0]
        add(draw(pl), 700)
        add(draw(pl, L, a, 0.0), 450)
        K = 9
        for k in range(1, K + 1):
            t = k / K; s = 0.5 - 0.5 * math.cos(math.pi * t)
            add(draw(pl, L, a + (a2 - a) * s, 0.45 * math.sin(math.pi * t)), 60)
        q = dict(pl); q[L] = (a2, a2 + L)
        add(draw(q, L, a2, 0.0, done=True), 650)
    add(draw(q), 1200)
    strip = Image.new("RGB", (frames[0].width, frames[0].height * 3))     # palette must hold ink, amber and teal
    for k, i in enumerate((0, 6, 11)): strip.paste(frames[i], (0, frames[0].height * k))
    pal = strip.quantize(colors=48)
    fr = [f.quantize(palette=pal, dither=Image.Dither.NONE) for f in frames]
    fr[0].save("figures/card_moves.gif", save_all=True, append_images=fr[1:], duration=dur, loop=0, optimize=True)

if __name__ == "__main__":
    card_sequence(); card_moves()
