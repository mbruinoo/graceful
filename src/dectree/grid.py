#!/usr/bin/env python3
"""Pixel map of all bracket placements on m dots, for m = 4..MAX.

usage: python3 grid.py MAX OUT.svg

One cell per bracket vector ((m-1)! cells). The rows of the triangle are
dealt alternately to the two axes, shortest bracket to x, next to y, and so
on, so that longer brackets cut the picture into coarser blocks.
Colours: green = tree, every bracket attached on the way down (a growth
placement); amber = tree, but some bracket floated on the way; reds = a loop,
darker the earlier (longer bracket) it closes.
"""
import sys, itertools
MAX = int(sys.argv[1]); OUT = sys.argv[2]
RED = {1: "#f4b6b0", 2: "#e57368", 3: "#c62828", 4: "#8e1414", 5: "#4a0707"}
def classify(m, starts):            # starts[d] for d = m-1 .. 1
    comp = list(range(m)); used = set(); fl = False
    for d in range(m - 1, 0, -1):
        a = starts[d]; b = a + d
        if comp[a] == comp[b]: return ('loop', d)
        if used and a not in used and b not in used: fl = True
        ca, cb = comp[a], comp[b]
        comp = [ca if c == cb else c for c in comp]
        used |= {a, b}
    return ('float', 0) if fl else ('grow', 0)
out = []; Y = 80; W = 1330
CELL = {4: 40, 5: 30, 6: 20, 7: 14, 8: 12, 9: 4}
def panel(m, X, Y):
    c = CELL[m]
    xd = [d for d in range(1, m - 1) if d % 2 == 1][::-1]   # coarse -> fine
    yd = [d for d in range(1, m - 1) if d % 2 == 0][::-1]
    def coord(ds, starts):
        v = 0
        for d in ds: v = v * (m - d) + starts[d]
        return v
    nx = 1
    for d in xd: nx *= m - d
    ny = 1
    for d in yd: ny *= m - d
    cnt = {}
    for t in itertools.product(*[range(m - d) for d in range(1, m)]):
        starts = {d: t[d - 1] for d in range(1, m)}
        k, d = classify(m, starts); cnt[(k, d)] = cnt.get((k, d), 0) + 1
        col = "#2e9e4f" if k == 'grow' else "#f2a900" if k == 'float' else RED[d]
        out.append(f'<rect x="{X+coord(xd,starts)*c}" y="{Y+coord(yd,starts)*c}" width="{c}" height="{c}" fill="{col}"/>')
    for ds, n, horiz in ((xd, nx, False), (yd, ny, True)):
        step = 1
        for lvl, d in enumerate(ds[::-1]):                   # fine -> coarse
            step *= m - d
            w = 0.6 + 1.3 * lvl
            for i in range(0, n + 1, step // (m - d)):
                if lvl and i % (step // (m - d)): continue
                p = i * c
                if horiz: out.append(f'<line x1="{X}" y1="{Y+p}" x2="{X+nx*c}" y2="{Y+p}" stroke="white" stroke-width="{w}"/>')
                else: out.append(f'<line x1="{X+p}" y1="{Y}" x2="{X+p}" y2="{Y+ny*c}" stroke="white" stroke-width="{w}"/>')
    tot = sum(cnt.values()); g = cnt.get(('grow', 0), 0); f = cnt.get(('float', 0), 0)
    out.append(f'<text x="{X}" y="{Y-26}" font-size="16" font-weight="700" fill="#222">{m} dots</text>')
    out.append(f'<text x="{X}" y="{Y-8}" font-size="12" fill="#555">{g+f} trees of {tot}{f" ({g} green, {f} amber)" if m > 5 else ""}</text>')
    print(f'm={m} cells={tot} trees={g+f} growth={g} floated={f} loops_by_length=' + str({d: n for (k, d), n in sorted(cnt.items()) if k == "loop"}))
    return nx * c, ny * c
X = 30; rowh = 0
for m in range(4, MAX + 1):
    c = CELL[m]
    w = c; 
    for d in range(1, m - 1):
        if d % 2 == 1: w *= m - d
    if X + w > W: X = 30; Y += rowh + 75; rowh = 0
    pw, ph = panel(m, X, Y); X += pw + 50; rowh = max(rowh, ph)
H = Y + rowh + 70
ly = H - 28; lx = 30
for col, lab in (("#2e9e4f", "tree, every bracket attached on the way"), ("#f2a900", "tree, some bracket floated on the way"),
                 (RED[1], "loop closed by length 1"), (RED[2], "by length 2"), (RED[3], "by length 3"), (RED[4], "by length 4"), (RED[5], "by length 5")):
    out.append(f'<rect x="{lx}" y="{ly-12}" width="14" height="14" fill="{col}"/><text x="{lx+20}" y="{ly}" font-size="13" fill="#333">{lab}</text>')
    lx += 40 + 7.2 * len(lab)
out.append(f'<text x="30" y="22" font-size="13" fill="#555">One cell per way of placing the brackets. Across: start of the length-1 bracket (finest), then length 3, 5. Down: length 2 (finest), then 4, 6. White lines mark the coarser choices.</text>')
open(OUT, 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Helvetica,Arial,sans-serif"><rect width="100%" height="100%" fill="white"/>' + ''.join(out) + '</svg>\n')
