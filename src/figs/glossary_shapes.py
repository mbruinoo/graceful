#!/usr/bin/env python3
"""Glossary pictures: shapes of trees. Usage, from the top folder: python3 src/figs/glossary_shapes.py [picture ...]
Each shape is checked against its definition before drawing."""
from gloss_lib import *
import networkx as nx

def spine_dist(E, S):
    G = nx.Graph(E); return {x: min(nx.shortest_path_length(G, x, s) for s in S) for x in G}
def distant(E):
    """least k such that some path of the tree has every node within k steps"""
    G = nx.Graph(E); return min((max(spine_dist(E, P).values()), -len(P), P) for a in G for b in G for P in [nx.shortest_path(G, a, b)])
def along(E, P):
    """positions: the spine in a row, the rest hanging below it"""
    pos = {}; x0 = 0
    for i, s in enumerate(P):
        T = [e for e in E if not (set(e) <= set(P))]
        B = [s]; st = [s]
        while st:
            u = st.pop()
            for y in nbrs(T, u):
                if y not in B: B.append(y); st.append(y)
        if len(B) == 1: pos[s] = (x0, 0); x0 += 1.1; continue
        lay = layout([e for e in T if e[0] in B], s); w = max(p[0] for p in lay.values()); c = lay[s][0]
        for y in B: pos[y] = (x0 + lay[y][0] * .9, lay[y][1])
        x0 += w * .9 + 1.1
    return pos
def spineedges(P): return {(a, b): BLUE for a, b in zip(P, P[1:])}

def star_double():
    S = parse("(()()()()())"); D = parse("(()()()(()()))"); assert deg(S, 0) == 5 and sum(deg(D, x) > 1 for x in nodes(D)) == 2
    F, ax = fig(2, 9, 3.2); tree(ax[0], S, None, {0: ROOT}, None, "Star: one node joined to all the others")
    P = [x for x in nodes(D) if deg(D, x) > 1]; tree(ax[1], D, None, {x: BLUE for x in P}, None, "Double star: two joined nodes, the rest leaves"); save(F, "star_double_star")
def comb():
    E = [(i, i + 1) for i in range(4)] + [(i, 5 + i) for i in range(5)]; H = [(i, i + 1) for i in range(6)] + [(1, 7), (3, 8), (5, 9), (5, 10)]
    assert all(sum(deg(E, y) == 1 for y in nbrs(E, s)) == 1 for s in range(5)) and distant(H)[0] == 1 and all(deg(H, s) <= 2 for s in (0, 2, 4, 6))
    F, ax = fig(2, 11, 2.7); P = list(range(5)); tree(ax[0], E, None, {x: GREEN for x in range(5, 10)}, spineedges(P), "Comb: one leaf on every spine node", pos=along(E, P))
    P = list(range(7)); tree(ax[1], H, None, {x: GREEN for x in range(7, 11)}, spineedges(P), "Half-comb: every other spine node is bare", pos=along(H, P)); save(F, "comb")
def lobster():
    C = [0, "white", Y1, G1, B1]; F, ax = fig(3, 14, 3.6, [.8, 1, 1.3])
    for a, k, t in zip(ax, (1, 2, 3), ("Caterpillar", "Lobster", "3-distant tree")):
        E = spider(k, k, k) if k > 1 else parse("((()())(())())"); d, _, P = distant(E); assert d == k; D = spine_dist(E, P)
        tree(a, E, None, {x: {0: "white", 1: Y1, 2: G1, 3: B1}[D[x]] for x in D}, spineedges(P), t, f"farthest node: {k} step{'s' * (k > 1)} from the spine", pos=along(E, P))
    F.text(.5, -.02, "blue line: the spine.  Yellow: 1 step from it.  Green: 2 steps.  Pale blue: 3 steps", ha="center", fontsize=10, color=INK); save(F, "lobster")
def spider_():
    E = spider(3, 2, 1, 1); assert deg(E, 0) == 4 and all(deg(E, x) <= 2 for x in nodes(E) if x)
    F, ax = fig(1, 5.4, 3.8); tree(ax[0], E, None, {0: ROOT}, None, "A spider with legs 3, 2, 1, 1", "one centre, every leg a bare path"); save(F, "spider")
def tree_name():
    s = "((())(()()))"; E = parse(s); assert canon(E, 0) == "".join(s) or same_tree(E, parse(canon(E, 0)))
    P = parent_map(E, 0); ch = lambda x: [y for y in P if P[y] == x]
    w = lambda x: "(" + "".join(w(y) for y in ch(x)) + ")"; assert w(0) == s
    F, ax = fig(1, 6.4, 4.2); a = ax[0]; pos = tree(a, E, None, {0: ROOT}, None, "The name  " + s, "each pair of brackets is one node;\ninside it stand the nodes that hang on it", sx=1.5)
    for x, (px, py) in pos.items(): a.text(px + .27, py + .1, w(x), fontsize=10.5, color=BLUE, ha="left", va="center", family="DejaVu Sans Mono")
    a.set_xlim(-.7, max(p[0] for p in pos.values()) + 1.4); save(F, "tree_name")
def t_abl():
    E = [("w", "A"), ("w", "B"), ("w", "1"), ("1", "2"), ("2", "3")] + [("A", f"a{i}") for i in range(2)] + [("B", f"b{i}") for i in range(3)]; assert len(E) == 2 + 3 + 2 + 3 and is_tree(E)
    F, ax = fig(1, 6, 4.4); tree(ax[0], E, {x: x if x in ("w", "A", "B") else "" for x in {y for e in E for y in e}}, {"A": BLUE, "B": BLUE, "w": Y1}, {("w", "1"): GREEN, ("1", "2"): GREEN, ("2", "3"): GREEN}, "T(2, 3, 3)",
        "2 leaves on A, 3 leaves on B,\nand a bare path of 3 edges on the middle node w", r="w"); save(F, "t_abl")
def banana():
    E = parse("(((()()))((()()()))((()())))"); st = nbrs(E, 0); en = [y for s in st for y in nbrs(E, s) if y]; assert all(deg(E, s) == 2 for s in st) and all(sum(deg(E, y) == 1 for y in nbrs(E, h)) == deg(E, h) - 1 for h in en)
    F, ax = fig(1, 7, 4.2); tree(ax[0], E, None, {0: ROOT, **{s: Y1 for s in st}, **{h: BLUE for h in en}}, None, "A banana tree with 3 stems", "yellow: the stem nodes (older word: mids)\nblue: the end nodes that carry the leaves (older word: hubs)"); save(F, "banana")
def symmetrical():
    E = parse("((()())(()())(()()))"); P = parent_map(E, 0); d = {0: 0}
    for x in P:
        if x: d[x] = d[P[x]] + 1
    assert all(len({sum(P[y] == x for y in P) for x in P if d[x] == k}) == 1 for k in (0, 1, 2))
    F, ax = fig(1, 6.4, 3.6); tree(ax[0], E, None, {0: ROOT}, None, "A symmetrical tree, branching (3, 2)", "all nodes in a row have the same number of nodes below them"); save(F, "symmetrical")
spider_.__name__ = "spider"
if __name__ == "__main__": run([star_double, comb, lobster, spider_, tree_name, t_abl, banana, symmetrical])
