"""Figure 7 of paper/cordial/draft.md: one run of the chain in the appendix's proof of Hall's theorem, in Z7."""
import itertools
from PIL import Image, ImageDraw, ImageFont
K = 7

def run(z, y, w, p, r, c):
    pairs = {i: (y[i], w[i]) for i in range(K) if i not in (p, r)}
    frames = [(dict(pairs), None)]
    u, other = y[p], y[r]; v = (w[p], w[r]); i, t = p, c; cur = list(z)
    while True:
        b = (u - t) % K
        if b in v:
            pairs[i] = (u, b); pairs[r] = (other, v[1] if b == v[0] else v[0])
            frames.append((dict(pairs), r)); return frames
        j = next(j for j, q in pairs.items() if q[1] == b)
        aj = pairs.pop(j)[0]; pairs[i] = (u, b)
        frames.append((dict(pairs), i))
        u, other = other, aj; i, t = j, cur[j]

best = None
z = [0] * K
for perm in itertools.permutations(range(K)):
    y = list(range(K)); w = list(perm)
    z = [(a - b) % K for a, b in zip(y, w)]
    for c in range(K):
        if c == z[0]:
            continue
        f = run(z, y, w, 0, K - 1, c)
        if len(f) == 4:
            best = (z, f, c); break
    if best:
        break
z, frames, c = best
S = 2
try:
    F = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 15 * S)
except OSError:
    F = ImageFont.load_default(15 * S)
W, H = 700, 70 + 80 * len(frames)
im = Image.new("RGB", (W * S, H * S), "white"); d = ImageDraw.Draw(im)
def text(x, y, t, anchor="mm"):
    d.text((x * S, y * S), t, fill="black", font=F, anchor=anchor)
text(W / 2, 14, f"Z7: change the difference at p from {z[0]} to {c}; r takes what is left.")
text(W / 2, 34, "In each box: first entry, second entry, difference. Orange: just given.")
names = ["p"] + [str(i + 1) for i in range(1, K - 1)] + ["r"]
x0, dx = 190, 70
for i in range(K):
    text(x0 + i * dx, 58, names[i])
for n, (pairs, new) in enumerate(frames):
    top = 70 + 80 * n
    text(12, top + 36, "p and r removed" if n == 0 else ("end" if n == len(frames) - 1 else f"step {n}"), "lm")
    for i in range(K):
        have = i in pairs
        hot = i == new and n > 0
        d.rectangle([(x0 + i * dx - 28) * S, (top + 3) * S, (x0 + i * dx + 28) * S, (top + 73) * S],
                    fill="#f6c85f" if hot else ("#dbe9f6" if have else "white"), outline="#555", width=S)
        rows = [str(pairs[i][0]), str(pairs[i][1]), "= " + str((pairs[i][0] - pairs[i][1]) % K)] if have else ["", "–", ""]
        for j, t in enumerate(rows):
            text(x0 + i * dx, top + 18 + 20 * j, t)
if frames[-1][1] is not None:
    pass
im.save("figures/cordial_hall_chain.png")
