#!/usr/bin/env python3
"""Draw a block of family Rot3 (n legs of length 2, n of length 3, offset m) on the rank line.
Above the line: each source -> its first label (rotation rho in blue, rho3 in green).
Below the line: each valley -> its tip (orange).  Usage: draw.py m n > out.svg"""
import sys
sys.dont_write_bytecode = True
from family import block
m, n = int(sys.argv[1]), int(sys.argv[2])
legs = block(m, n); p = 4*n - 2*m - 1
W, H, dx, y0 = 60 + 5*n*14, 420, 14, 230
X = lambda r: 30 + (r - 0.5) * dx
role = {}
for L in legs:
    r = [x - m for x in L]
    role[r[0]] = 'F'
    if len(r) == 3: role[r[1]] = 'V'; role[r[2]] = 'T'
    else: role[r[1]] = 'e'
col = {'V': '#c0392b', 'e': '#7f8c8d', 'T': '#e67e22', 'F': '#2c3e50'}
out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" font-family="sans-serif" font-size="11">',
       f'<rect width="{W}" height="{H}" fill="#ffffff"/>',
       f'<text x="30" y="20">Family Rot3, m={m}, n={n}: ranks 1..{5*n} (label = m + rank); p={p}, q={2*n-p}</text>',
       '<text x="30" y="36">dots: red valley, grey even tip, orange odd tip, dark first label</text>',
       '<text x="30" y="52">above: source to first label (blue rho on [1,p], green rho3 on [p+1,2n]); below: valley to tip</text>']
for L in legs:
    r = [x - m for x in L]
    a, b = X(r[1]), X(r[0]); h = (b - a) * 0.28
    c = '#2471a3' if r[1] <= p else '#229954'
    out.append(f'<path d="M{a:.1f},{y0} Q{(a+b)/2:.1f},{y0-h:.1f} {b:.1f},{y0}" fill="none" stroke="{c}" stroke-width="1" opacity="0.8"/>')
    if len(r) == 3:
        a, b = X(r[1]), X(r[2]); h = (b - a) * 0.35
        out.append(f'<path d="M{a:.1f},{y0} Q{(a+b)/2:.1f},{y0+h:.1f} {b:.1f},{y0}" fill="none" stroke="#e67e22" stroke-width="1"/>')
for r in range(1, 5*n + 1):
    out.append(f'<circle cx="{X(r):.1f}" cy="{y0}" r="3.5" fill="{col[role[r]]}"/>')
    if r % 5 == 0 or r == 1: out.append(f'<text x="{X(r)-4:.1f}" y="{y0+16}" fill="#555">{r}</text>')
for r, lab in ((p + 0.5, 'p'), (2*n + 0.5, '2n'), (3*n + 0.5, '3n')):
    out.append(f'<line x1="{X(r):.1f}" y1="{y0-8}" x2="{X(r):.1f}" y2="{y0+8}" stroke="#000"/><text x="{X(r)-6:.1f}" y="{y0+30}">{lab}</text>')
out.append('</svg>')
print("\n".join(out))
