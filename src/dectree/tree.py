#!/usr/bin/env python3
"""Draw the longest-first decision tree of bracket placements on m dots.

usage: python3 tree.py M OUT.svg

Row for length d has start slots 0..m-1-d. A node is green if its bracket
attaches to the brackets above (touches exactly one used slot), amber if it
floats (touches none; a shorter bracket may tie it in later), red if it
closes a loop. A red node is a dead end and is not continued.
Prints: paths in the full triangle, lines that are trees, floating nodes,
loops by row.
"""
import sys
m = int(sys.argv[1]); OUT = sys.argv[2]
G, A, R, K = "#1a7f37", "#b26a00", "#c62828", "#333"
LW = 58 if m <= 5 else 27          # leaf spacing
RL = 17 if m <= 5 else 10          # leaf radius
X0 = 110

class N: pass
def build(d, a, edges, used, comp):
    n = N(); n.d, n.a = d, a; n.kids = []
    b = a + d
    ca, cb = comp[a], comp[b]
    if ca == cb and a in used and b in used: n.st = 'loop'
    elif a not in used and b not in used and used: n.st = 'float'
    else: n.st = 'ok'
    n.edges = edges + [(a, b)]
    if n.st != 'loop' and d > 1:
        comp2 = [ca if c == cb else c for c in comp]
        for a2 in range(m - (d - 1)):
            n.kids.append(build(d - 1, a2, n.edges, used | {a, b}, comp2))
    return n
root = build(m - 1, 0, [], set(), list(range(m)))

pos = [0]
def place(n):
    if n.kids:
        for k in n.kids: place(k)
        n.x = (n.kids[0].x + n.kids[-1].x) / 2
    else:
        n.x = X0 + LW * pos[0] + LW / 2; pos[0] += 1
place(root)
W = int(X0 + LW * pos[0] + 30)
gap = [0, 0, 100, 120, 140, 160, 170]
ys = {}; y = 70
for d in range(m - 1, 0, -1):
    ys[d] = y; y += 110 + 25 * (m - 1 - d)
out = []; stats = dict(trees=0, floats=0, loops={})
def col(st): return {'ok': G, 'float': A, 'loop': R}[st]
def draw(n, parent=None):
    y = ys[n.d]; r = 17 if n.d > 1 or m <= 5 else RL
    if n.d == 1 and m > 5: r = RL
    c = col(n.st)
    if parent:
        out.append(f'<line x1="{parent.x:.1f}" y1="{ys[parent.d]+17}" x2="{n.x:.1f}" y2="{y-r}" stroke="{R if n.st=="loop" else "#aaa"}" stroke-width="1.2"'
                   + (' stroke-dasharray="4 3"' if n.st == 'loop' else '') + '/>')
    out.append(f'<circle cx="{n.x:.1f}" cy="{y}" r="{r}" fill="white" stroke="{c}" stroke-width="2.2"/>')
    out.append(f'<text x="{n.x:.1f}" y="{y+r*0.36:.1f}" text-anchor="middle" font-size="{int(r*1.1)}" font-weight="700" fill="{c}">{n.a}</text>')
    wide = n.d >= 3 or m <= 5 and n.d > 1
    if wide:
        out.append(f'<text x="{n.x+r+6:.1f}" y="{y+5}" font-size="13" fill="#666">joins {n.a}–{n.a+n.d}</text>')
    elif n.d == 1 and m <= 5:
        out.append(f'<text x="{n.x:.1f}" y="{y+34}" text-anchor="middle" font-size="12" fill="#666">{n.a}–{n.a+1}</text>')
    if n.st == 'float': stats['floats'] += 1
    if n.st == 'loop': stats['loops'][n.d] = stats['loops'].get(n.d, 0) + 1
    if n.st == 'loop' or n.d == 1:
        mini(n.x, y + (78 if m <= 5 else 44), n.edges, n.st != 'loop')
        if n.st != 'loop': stats['trees'] += 1
    for k in n.kids: draw(k, n)
def mini(x, y, edges, ok):
    s = 10 if m <= 5 else 4.2; x0 = x - (m - 1) * s / 2
    for i, (a, b) in enumerate(edges):
        bad = (not ok) and i == len(edges) - 1
        r = (b - a) * s / 2
        out.append(f'<path d="M{x0+a*s:.1f},{y} A{r:.1f},{r:.1f} 0 0 1 {x0+b*s:.1f},{y}" fill="none" stroke="{R if bad else (K if ok else "#999")}" stroke-width="{1.8 if bad else 1.1}"/>')
    for i in range(m):
        out.append(f'<circle cx="{x0+i*s:.1f}" cy="{y}" r="{2.6 if m<=5 else 1.5}" fill="{K if ok else "#999"}"/>')
    out.append(f'<text x="{x:.1f}" y="{y+18}" text-anchor="middle" font-size="13" fill="{G if ok else R}">{"✓" if ok else "✗"}</text>')
draw(root)
total = 1
for i in range(1, m): total *= i
for d in ys:
    out.append(f'<text x="12" y="{ys[d]+5}" font-size="14" fill="#444">length {d}</text>')
H = ys[1] + (150 if m <= 5 else 110)
title = f'{m} dots: every way to place the {m-1} brackets, longest first — {stats["trees"]} of {total} are trees'
out.append(f'<text x="{W/2}" y="30" text-anchor="middle" font-size="22" font-weight="700" fill="#222">{title}</text>')
out.append(f'<text x="{W/2}" y="{H-14}" text-anchor="middle" font-size="14" fill="#555">Number = start slot of the bracket. Green = attaches. Amber = floats (touches nothing yet). Red dashed = closes a loop: dead end, not continued. Finished lines are drawn at the bottom of each path.</text>')
open(OUT, 'w').write(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="Helvetica,Arial,sans-serif"><rect width="100%" height="100%" fill="white"/>' + ''.join(out) + '</svg>\n')
print(f'm={m} paths={total} trees={stats["trees"]} floating_nodes={stats["floats"]} loops_by_length={stats["loops"]} size={W}x{H}')
