#!/usr/bin/env python3
"""Pyramid of bracket positions for m = 4..MAX, one hexagon per cell.

usage: python3 pyramid.py MAX OUT.svg

Row for length d (longest on top) has cells for start slots 0..m-1-d.
The number in a cell is how many of the tree placements on m dots put that
bracket there; the shade is that number as a share of all tree placements.
"""
import sys, itertools, math
MAX = int(sys.argv[1]); OUT = sys.argv[2]
def is_tree(m, t):
    comp = list(range(m))
    for d in range(m - 1, 0, -1):
        a = t[d - 1]; ca, cb = comp[a], comp[a + d]
        if ca == cb: return False
        comp = [ca if c == cb else c for c in comp]
    return True
out = []; R = 26; dx = R * math.sqrt(3); dy = R * 1.5
X = 40; Y = 100; W = 1500; rowh = 0
def hexpts(cx, cy):
    return ' '.join(f'{cx + R*math.cos(math.radians(60*k-90)):.1f},{cy + R*math.sin(math.radians(60*k-90)):.1f}' for k in range(6))
for m in range(4, MAX + 1):
    cnt = {}; tot = 0
    for t in itertools.product(*[range(m - d) for d in range(1, m)]):
        if is_tree(m, t):
            tot += 1
            for d in range(1, m): cnt[(d, t[d - 1])] = cnt.get((d, t[d - 1]), 0) + 1
    w = (m - 1) * dx
    if X + w > W: X = 40; Y += rowh + 90; rowh = 0
    out.append(f'<text x="{X}" y="{Y-34}" font-size="17" font-weight="700" fill="#222">{m} dots</text><text x="{X+62}" y="{Y-34}" font-size="13" fill="#555">{tot} tree placements</text>')
    for d in range(m - 1, 0, -1):
        r = m - 1 - d; n = m - d
        for a in range(n):
            cx = X + w / 2 + (a - (n - 1) / 2) * dx; cy = Y + r * dy
            c = cnt.get((d, a), 0); f = c / tot
            g = int(255 - 175 * f); col = f'rgb({int(255-215*f)},{int(255-110*f)},{int(255-190*f)})'
            out.append(f'<polygon points="{hexpts(cx,cy)}" fill="{col}" stroke="#888" stroke-width="1"/>')
            out.append(f'<text x="{cx:.1f}" y="{cy+5:.1f}" text-anchor="middle" font-size="{13 if c<1000 else 11}" fill="{"#fff" if f>0.6 else "#222"}">{c}</text>')
        if m == MAX: out.append(f'<text x="{X+w+dx/2+8:.1f}" y="{Y+r*dy+5:.1f}" font-size="12" fill="#666">length {d}</text>')
    print(m, tot, [[cnt.get((d, a), 0) for a in range(m - d)] for d in range(m - 1, 0, -1)])
    X += w + dx + 40; rowh = max(rowh, (m - 2) * dy + 2 * R)
H = int(Y + rowh + 30)
out.append(f'<text x="40" y="24" font-size="13" fill="#555">Each hexagon is one place a bracket can start (longest bracket on top, start slot 0 at the left). Number = how many tree placements use it.</text>')
open(OUT, 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Helvetica,Arial,sans-serif"><rect width="100%" height="100%" fill="white"/>' + ''.join(out) + '</svg>\n')
