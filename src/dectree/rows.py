#!/usr/bin/env python3
"""Left-aligned pixel rows of the full decision tree, m = 4..MAX.

usage: python3 rows.py MAX OUT.svg

Row k (from the top, longest bracket first) has k! pixels, in order: the
children of pixel i are pixels i*(k+1) .. i*(k+1)+k of the next row.
green = no loop so far; red = this bracket closes a loop; black = a loop was
already closed higher up (dead end).
"""
import sys
MAX = int(sys.argv[1]); OUT = sys.argv[2]
G, R, B = "#2e9e4f", "#e53935", "#111111"
FULL = 5040; out = []; Y = 50
for m in range(4, MAX + 1):
    fact = 1
    for i in range(2, m): fact *= i
    s = min(40, FULL // fact); h = s if s > 1 else 7
    out.append(f'<text x="20" y="{Y+18}" font-size="20" font-weight="700" fill="#222">{m} dots</text>')
    Y += 30
    row = [(G, list(range(m)))]          # (colour, components) per pixel; first bracket 0..m-1
    row[0][1][m - 1] = 0
    cnt = []
    for d in range(m - 1, 0, -1):
        if d < m - 1:
            new = []
            for col, comp in row:
                for a in range(m - d):
                    if col != G: new.append((B, None)); continue
                    ca, cb = comp[a], comp[a + d]
                    if ca == cb: new.append((R, None))
                    else: new.append((G, [ca if c == cb else c for c in comp]))
            row = new
        x = 0; run = None                 # merge equal neighbours into one rect
        for i, (col, _) in enumerate(row + [(None, None)]):
            if run and col != run[0]:
                out.append(f'<rect x="{20+run[1]*s}" y="{Y}" width="{(i-run[1])*s}" height="{h}" fill="{run[0]}"/>'); run = None
            if run is None and col: run = (col, i)
        cnt.append((sum(c == G for c, _ in row), sum(c == R for c, _ in row), sum(c == B for c, _ in row)))
        Y += h + (1 if s > 3 else 0)
    print(f'm={m} pixel={s} rows(green,red,black)={cnt}')
    Y += 30
out.append('<text x="20" y="26" font-size="16" fill="#555">Row k has k! pixels, left-aligned, longest bracket on top. Green = still a forest. Red = this bracket closes a loop. Black = dead end (a loop was closed above).</text>')
W = FULL + 40
open(OUT, 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{Y}" viewBox="0 0 {W} {Y}" shape-rendering="crispEdges" font-family="Helvetica,Arial,sans-serif"><rect width="100%" height="100%" fill="white"/>' + ''.join(out) + '</svg>\n')
