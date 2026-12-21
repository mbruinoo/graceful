#!/usr/bin/env python3
"""Leaves of the decision tree, by tree shape.

usage: python3 leaves.py MMIN MMAX

Enumerates every green leaf (tree placement) on m dots and records, per leaf:
  path    start slots of brackets m-1, m-2, ..., 1 (row order)
  pos     index in the bottom row (mixed radix: children of node i in row k
          are i*(k+1) .. i*(k+1)+k of row k+1)
  ambers  number of floating brackets on the path (touch no used slot;
          0 ambers = growth placement, Conjecture B)
  gblock  number of greens in the leaf's bottom block
  grank   rank of the leaf among the greens of its bottom block (0 = first)
  ext     True if at every row the chosen child is the first or last green
          among its siblings
  canon   canonical string of the tree drawn
Then runs the tournament of candidate statements in CANDIDATES and prints,
for each, the smallest m with a tree not covered and one such tree.
"""
import sys
from collections import defaultdict

def tree_canon(m, edges):
    adj = defaultdict(list)
    for a, b in edges: adj[a].append(b); adj[b].append(a)
    # centre(s) by peeling leaves
    deg = {v: len(adj[v]) for v in range(m)}; layer = [v for v in range(m) if deg[v] <= 1]; rem = m
    while rem > 2:
        rem -= len(layer); nxt = []
        for v in layer:
            for u in adj[v]:
                deg[u] -= 1
                if deg[u] == 1: nxt.append(u)
            deg[v] = 0
        layer = nxt
    def enc(v, p):
        return '(' + ''.join(sorted(enc(u, v) for u in adj[v] if u != p)) + ')'
    return min(enc(c, -1) for c in layer)

def leaves(m):
    out = []
    def rec(d, comp, used, path, ambers, ext, edges, sibinfo):
        if d == 0:
            out.append(dict(path=tuple(path), ambers=ambers, ext=ext, edges=list(edges),
                            gblock=sibinfo[0], grank=sibinfo[1])); return
        greens = [a for a in range(m - d) if comp[a] != comp[a + d]]
        for i, a in enumerate(greens):
            b = a + d; x, y = comp[a], comp[b]
            fl = bool(used) and a not in used and b not in used
            rec(d - 1, [x if c == y else c for c in comp], used | {a, b}, path + [a],
                ambers + fl, ext and (i == 0 or i == len(greens) - 1), edges + [(a, b)],
                (len(greens), i))
    rec(m - 1, list(range(m)), frozenset(), [], 0, True, [], (1, 0))
    for L in out:
        p = 0
        for k, a in enumerate(L['path']):      # row k+1 has k+1 choices; row 1 has 1
            p = p * (k + 1) + a
        L['pos'] = p
        L['canon'] = tree_canon(m, L['edges'])
    return out

def prefix(pre):
    return lambda L: L['path'][1:1 + len(pre)] == pre

CANDIDATES = [
    ('growth: a leaf with no amber on its path (Conjecture B)', lambda L: L['ambers'] == 0),
    ('at most one amber on the path', lambda L: L['ambers'] <= 1),
    ('a leaf in a bottom block with exactly 2 greens', lambda L: L['gblock'] == 2),
    ('a growth leaf in a bottom block with exactly 2 greens', lambda L: L['gblock'] == 2 and L['ambers'] == 0),
    ('a leaf that is the first green of its bottom block', lambda L: L['grank'] == 0),
    ('a leaf that is first or last green of its bottom block', lambda L: L['grank'] == 0 or L['grank'] == L['gblock'] - 1),
    ('a leaf whose every choice is the first or last green among siblings', lambda L: L['ext']),
    ('a growth leaf whose every choice is first or last green', lambda L: L['ext'] and L['ambers'] == 0),
    ('a leaf under prefix p_{m-2}=0, p_{m-3}=0', prefix((0, 0))),
    ('a leaf under prefix p_{m-2}=0, p_{m-3}=1', prefix((0, 1))),
    ('a leaf under prefix p_{m-2}=0, p_{m-3}=2', prefix((0, 2))),
    ('a leaf under prefix p_{m-2}=0, p_{m-3} in {0,1}', lambda L: L['path'][1] == 0 and L['path'][2] in (0, 1)),
    ('a leaf with every start slot at most 1 (staircase-like)', lambda L: max(L['path']) <= 1),
    ('a leaf with the length-1 bracket at slot 0 or m-2', lambda L: L['path'][-1] in (0, len(L['path']) - 1)),
    ('a leaf in the left quarter of the bottom row', None),   # filled per m
    ('a growth leaf under prefix p_{m-2}=0, p_{m-3} in {0,1}', lambda L: L['ambers'] == 0 and L['path'][1] == 0 and L['path'][2] in (0, 1)),
    ('a growth leaf with p_{m-2}=0, p_{m-3}=0', lambda L: L['ambers'] == 0 and L['path'][1:3] == (0, 0)),
    ('a growth leaf with p_{m-2}=0, p_{m-3}=1', lambda L: L['ambers'] == 0 and L['path'][1:3] == (0, 1)),
    ('a growth leaf with p_{m-2}=0, p_{m-3}=2', lambda L: L['ambers'] == 0 and L['path'][1:3] == (0, 2)),
]
# statements about the leftmost leaf of each tree (key 'LEFT:'): f gets the leftmost leaf
LEFTMOST = [
    ('LEFT: the leftmost leaf of T is a growth placement', lambda L: L['ambers'] == 0),
    ('LEFT: the leftmost leaf of T has at most one amber', lambda L: L['ambers'] <= 1),
    ('LEFT: the leftmost leaf of T has p_{m-3} <= 1', lambda L: L['path'][2] <= 1),
]

def tournament(mmin, mmax):
    dead = {}
    for m in range(mmin, mmax + 1):
        Ls = leaves(m); shapes = defaultdict(list)
        for L in Ls: shapes[L['canon']].append(L)
        nb = 1
        for i in range(2, m): nb *= i
        print(f'm={m}: green leaves {len(Ls)}, tree shapes {len(shapes)}, bottom row {nb}', flush=True)
        for name, f in CANDIDATES:
            if name in dead: continue
            if f is None: f = lambda L: L['pos'] < nb / 4
            miss = [c for c, ls in shapes.items() if not any(f(L) for L in ls)]
            if miss:
                ex = min(miss, key=len)
                ls = shapes[ex]
                dead[name] = (m, len(miss), ex, ls[0]['edges'])
        for name, f in LEFTMOST:
            if name in dead: continue
            miss = [c for c, ls in shapes.items() if not f(min(ls, key=lambda L: L['pos']))]
            if miss:
                ex = min(miss, key=len); dead[name] = (m, len(miss), ex, min(shapes[ex], key=lambda L: L['pos'])['edges'])
        for name, _ in CANDIDATES + LEFTMOST:
            st = f'FAILS at m={dead[name][0]} ({dead[name][1]} shapes uncovered), e.g. {dead[name][2]} drawn by {dead[name][3]}' if name in dead else 'survives'
            print(f'   {name}: {st}')
    return dead

if __name__ == '__main__':
    if len(sys.argv) > 3:   # only the named candidate indices (to push survivors further)
        keep = set(int(x) for x in sys.argv[3].split(','))
        allc = CANDIDATES + LEFTMOST
        CANDIDATES[:] = [c for i, c in enumerate(allc) if i in keep and not c[0].startswith('LEFT')]
        LEFTMOST[:] = [c for i, c in enumerate(allc) if i in keep and c[0].startswith('LEFT')]
    tournament(int(sys.argv[1]), int(sys.argv[2]))
