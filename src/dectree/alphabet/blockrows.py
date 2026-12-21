#!/usr/bin/env python3
"""Pixel rows of the decision tree for one m, with block dividers and one tree's leaves.

usage: python3 blockrows.py M OUT.svg [--dividers] [--tree "u v u v ..."]

Row k (longest bracket on top) has k! pixels; the children of pixel i are pixels
i*(k+1) .. i*(k+1)+k of the next row. Colours as in ../rows.py: green = no loop so far,
red = this bracket closes a loop, black = a loop was closed above.
--dividers  draws a thin white gap between blocks (the k+1 children of one pixel) and a
            taller grey tick between blocks of the row above.
--tree      highlights every leaf drawing that tree shape (any labelling of the edge list):
            blue = growth leaf (no floating bracket on its path, Conjecture B),
            light blue = other leaf; under each row a blue bar marks ancestors of those leaves.
"""
import sys
from leaves import tree_canon
m = int(sys.argv[1]); OUT = sys.argv[2]
DIV = '--dividers' in sys.argv
TREE = None
if '--tree' in sys.argv:
    e = list(map(int, sys.argv[sys.argv.index('--tree') + 1].split()))
    TREE = tree_canon(m, list(zip(e[::2], e[1::2])))
G, R, B, BL, LB = "#2e9e4f", "#e53935", "#111111", "#1565c0", "#90caf9"
# nodes per row: (colour, comp, used, edges, growth)
rows = [[('G', [0 if i == m - 1 else i for i in range(m)], {0, m - 1}, [(0, m - 1)], True)]]
for d in range(m - 2, 0, -1):
    new = []
    for col, comp, used, edges, gr in rows[-1]:
        for a in range(m - d):
            if col != 'G': new.append(('B', None, None, None, False)); continue
            b = a + d; ca, cb = comp[a], comp[b]
            if ca == cb: new.append(('R', None, None, None, False)); continue
            fl = a not in used and b not in used
            new.append(('G', [ca if c == cb else c for c in comp], used | {a, b}, edges + [(a, b)], gr and not fl))
    rows.append(new)
nb = len(rows[-1])
mark = [set() for _ in rows]; hit = {}
if TREE:
    for i, (col, comp, used, edges, gr) in enumerate(rows[-1]):
        if col == 'G' and tree_canon(m, edges) == TREE: hit[i] = gr
    for i in hit:
        j = i
        for k in range(len(rows) - 1, -1, -1):
            mark[k].add(j); j //= (k + 1) if k > 0 else 1
s = max(3 if nb <= 720 else 1, min(40, 1800 // nb)); gap = (2 if s >= 10 else 1) if DIV and s >= 3 else 0
W = 40 + nb * s + 20; out = []; Y = 60
def X(k, i):
    w = nb // len(rows[k])            # pixel i of row k spans w bottom pixels
    return 20 + i * w * s
for k, row in enumerate(rows):
    h = 22 if s >= 3 else 14; w = nb // len(row)
    for i, (col, *_ ) in enumerate(row):
        c = {'G': G, 'R': R, 'B': B}[col]
        if k == len(rows) - 1 and i in hit: c = BL if hit[i] else LB
        x = X(k, i); ww = w * s
        if DIV and k > 0 and i % (k + 1) == 0 and i > 0: x += gap; ww -= gap
        out.append(f'<rect x="{x}" y="{Y}" width="{max(ww - (gap if DIV and w == 1 else 0), 1)}" height="{h}" fill="{c}"/>')
        if DIV and k > 0 and i % (k + 1) == 0 and i > 0 and (i // (k + 1)) % k == 0 and k > 1:
            out.append(f'<rect x="{X(k, i) - 1}" y="{Y - 4}" width="1" height="{h + 8}" fill="#9e9e9e"/>')
    if TREE and k == len(rows) - 1:
        for i in hit:
            out.append(f'<polygon points="{X(k, i) + s / 2 - 5},{Y + h + 12} {X(k, i) + s / 2 + 5},{Y + h + 12} {X(k, i) + s / 2},{Y + h + 4}" fill="{BL if hit[i] else LB}"/>')
        Y += 10
    if TREE:
        for i in mark[k]:
            out.append(f'<rect x="{X(k, i)}" y="{Y + h + 1}" width="{max(w * s - gap, 1)}" height="3" fill="{BL}"/>')
    out.append(f'<text x="{W - 15}" y="{Y + h - 6}" font-size="11" text-anchor="end" fill="#666"></text>')
    Y += h + (8 if TREE else 4)
title = f'{m} dots: decision tree rows, {nb} bottom pixels'
if TREE:
    title += f'; tree {sys.argv[sys.argv.index("--tree") + 1]}: {len(hit)} leaves, {sum(hit.values())} growth (blue), {len(hit) - sum(hit.values())} other (light blue)'
out.insert(0, f'<text x="20" y="30" font-size="15" fill="#222">{title}</text>')
Y += 10
open(OUT, 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{Y}" viewBox="0 0 {W} {Y}" shape-rendering="crispEdges" font-family="Helvetica,Arial,sans-serif"><rect width="100%" height="100%" fill="white"/>' + ''.join(out) + '</svg>\n')
print(f'm={m} pixel={s} bottom={nb} leaves of tree={len(hit)} growth={sum(hit.values())} -> {OUT}')
