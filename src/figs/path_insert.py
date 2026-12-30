"""figures/path_insert.png: eight new nodes put into an edge, numbers and lengths mod 4 (src/gracious/MOD8.md)."""
from PIL import Image, ImageDraw, ImageFont
import os
W, H = 1600, 520
im = Image.new('RGB', (W, H), 'white'); d = ImageDraw.Draw(im)
def font(s):
    try: return ImageFont.truetype('DejaVuSans.ttf', s)
    except OSError: return ImageFont.load_default()
F, f = font(32), font(26)
def row(y, nums, cols, new, old_last=False):
    step = 140; x0 = (W - step * (len(nums) - 1)) // 2
    for i in range(len(nums) - 1):
        a, b = nums[i], nums[i + 1]
        ln = (a - b) % 4 if cols[i] else (b - a) % 4
        kept = old_last and i == len(nums) - 2
        d.line([x0 + i * step, y, x0 + (i + 1) * step, y], fill=(30, 90, 200) if kept else (0, 0, 0), width=4)
        d.text((x0 + i * step + step // 2, y - 30), str(ln), fill=(200, 80, 0), font=f, anchor='mm')
    for i, z in enumerate(nums):
        x = x0 + i * step
        d.ellipse([x - 28, y - 28, x + 28, y + 28], fill=(255, 230, 150) if i in new else (210, 225, 245), outline='black', width=3)
        d.text((x, y), str(z), fill='black', font=F, anchor='mm')
x, yv = 1, 3
cyc = [z for i in range(4) for z in (i, -i % 4)]           # tops i (even places), bottoms -i
j = next(i for i in range(0, 8, 2) if cyc[i] == x)
rot = cyc[j:] + cyc[:j]
path = [x] + rot[1:] + [x, yv]
cols = [1 ^ (i & 1) for i in range(len(path))]
d.text((40, 40), 'Before: one edge, numbers 1 and 3 (mod 4). Its length is in orange.', fill='black', font=f)
row(130, [x, yv], [1, 0], set())
d.text((40, 220), 'After: eight new nodes (yellow). They use 0, 1, 2, 3 twice each, and so do the eight new lengths;', fill='black', font=f)
d.text((40, 256), 'the last edge (blue) has the length of the old one.', fill='black', font=f)
row(380, path, cols, set(range(1, 9)), True)
assert sorted(path[1:-1]) == sorted([0, 1, 2, 3] * 2)
assert sorted((a - b) % 4 if cols[i] else (b - a) % 4 for i, (a, b) in enumerate(zip(path, path[1:]))) == sorted([0, 1, 2, 3] * 2 + [(x - yv) % 4])
im.save(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'figures', 'path_insert.png'))
