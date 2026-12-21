#!/usr/bin/env python3
"""The decision tree of tree.py reduced to coloured cells, for m = 4..MAX.

usage: python3 pix.py MAX OUT.svg

Same tree as tree.py (longest bracket on top, one row per length, children
left to right by start slot, a loop is a dead end and is not continued), but
each decision is just a cell sitting over its children: green = attaches,
amber = floats, red = closes a loop. No labels.
"""
import sys
MAX = int(sys.argv[1]); OUT = sys.argv[2]
COL = {'ok': "#2e9e4f", 'float': "#f2a900", 'loop': "#d32f2f"}
W = 2500; RH = 34; out = []; Y = 60
def build(m, d, a, used, comp):
    b = a + d; ca, cb = comp[a], comp[b]
    st = 'loop' if ca == cb else ('float' if used and a not in used and b not in used else 'ok')
    kids = []
    if st != 'loop' and d > 1:
        comp2 = [ca if c == cb else c for c in comp]
        kids = [build(m, d - 1, a2, used | {a, b}, comp2) for a2 in range(m - d + 1)]
    return [d, st, kids, 0, 0]          # d, state, kids, first column, columns
def span(n, c):
    n[3] = c
    if not n[2]: n[4] = 1; return c + 1
    for k in n[2]: c = span(k, c)
    n[4] = c - n[3]; return c
for m in range(4, MAX + 1):
    root = build(m, m - 1, 0, set(), list(range(m)))
    ncol = span(root, 0)
    cw = min(34, (W - 80) / ncol); X = (W - ncol * cw) / 2
    cnt = {}
    def draw(n, py=None, px=None):
        d, st, kids, c0, cs = n
        y = Y + (m - 1 - d) * (RH + 14)
        w = min(34, cs * cw - min(2, cw * 0.15))
        if d > 1: w = max(w, 6)             # keep early dead ends visible
        cx = X + (c0 + cs / 2) * cw
        if px is not None and cw > 3:
            out.append(f'<line x1="{px:.1f}" y1="{py+RH}" x2="{cx:.1f}" y2="{y}" stroke="#ccc" stroke-width="0.8"/>')
        out.append(f'<rect x="{cx-w/2:.2f}" y="{y}" width="{w:.2f}" height="{RH}" fill="{COL[st]}"/>')
        cnt[(d, st)] = cnt.get((d, st), 0) + 1
        for k in kids: draw(k, y, cx)
    draw(root)
    trees = cnt.get((1, 'ok'), 0) + cnt.get((1, 'float'), 0)
    out.append(f'<text x="30" y="{Y+22}" font-size="22" font-weight="700" fill="#222">{m} dots</text><text x="30" y="{Y+46}" font-size="15" fill="#555">{trees} trees</text>')
    print(f'm={m} columns={ncol} trees={trees} ' + ' '.join(f'len{d}:{cnt.get((d,"ok"),0)}g/{cnt.get((d,"float"),0)}a/{cnt.get((d,"loop"),0)}r' for d in range(m - 1, 0, -1)))
    Y += (m - 1) * (RH + 14) + 50
out.append(f'<text x="30" y="30" font-size="16" fill="#555">Each cell is one decision: where the next-shorter bracket starts. Green attaches, amber floats, red closes a loop (dead end, nothing drawn beneath it). Bottom row green or amber = a finished tree.</text>')
open(OUT, 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{Y}" viewBox="0 0 {W} {Y}" font-family="Helvetica,Arial,sans-serif"><rect width="100%" height="100%" fill="white"/>' + ''.join(out) + '</svg>\n')
