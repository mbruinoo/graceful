#!/usr/bin/env python3
"""Turn a file of live-search frames (the JSON lines a searcher prints) into a gif.
usage: frames_gif.py frames.jsonl out.gif [ms per frame]"""
import sys, json, re
from PIL import Image, ImageDraw
src, out = sys.argv[1], sys.argv[2]; ms = int(sys.argv[3]) if len(sys.argv) > 3 else 60
F = [json.loads(l) for l in open(src) if l.startswith('{')]
W, H, PAD = 900, 470, 30
n = F[0]['total']; base = H - 70
imgs = []; far = 0
for f in F:
    im = Image.new('P', (W, H), 0); im.putpalette([255,255,255, 34,34,34, 190,190,190, 192,57,43, 31,122,77, 59,130,196] + [0]*750)
    d = ImageDraw.Draw(im); done = f['done']; far = max(far, done); built = f.get('end') == 'built'
    top = max([max(a, b) for a, b, _ in f['edges']] + [1]); sx = (W - 2 * PAD) / top
    d.line([PAD, base, W - PAD, base], fill=2)
    for a, b, hl in sorted(f["edges"], key=lambda e: e[2]):
        a, b = min(a, b), max(a, b)
        x0, x1 = PAD + a * sx, PAD + b * sx; r = (x1 - x0) / 2; h = r * 0.8
        d.arc([x0, base - h, x1, base + h], 180, 360, fill=(4 if built else 3 if hl else 1), width=(3 if hl else 1))
    m = re.search(r'(\d+) positions tried, (\d+) s', f['msg'])
    d.text((PAD, 12), '75-vertex tree, 0 held fixed at the left: %d of %d placed (furthest so far %d)   %s positions tried, %s s%s'
           % (done, n, far, m.group(1), m.group(2), '   BUILT' if built else ''), fill=1)
    y = H - 34; d.rectangle([PAD, y, W - PAD, y + 12], outline=2)
    d.rectangle([PAD, y, PAD + (W - 2 * PAD) * done / n, y + 12], fill=(4 if built else 5))
    xf = PAD + (W - 2 * PAD) * far / n; d.line([xf, y - 4, xf, y + 16], fill=3, width=2)
    imgs.append(im)
imgs[0].save(out, save_all=True, append_images=imgs[1:] + [imgs[-1]] * 40, duration=ms, loop=0, optimize=True)
print(len(imgs), 'frames ->', out)
