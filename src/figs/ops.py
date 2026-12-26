"""Pictures for OPERATIONS.md: figures/ops_*.png.  Every labelling drawn is produced by src/ops/ops.py and tested
from the definition before it is drawn.
    python3 src/figs/ops.py"""
import itertools, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
import importlib.util
from gloss_lib import INK, ROOT, Y1, B1
# this file is also called ops.py, so the operations module is loaded by its path
spec = importlib.util.spec_from_file_location("tree_ops", os.path.join(HERE, "..", "ops", "ops.py"))
ops = importlib.util.module_from_spec(spec); spec.loader.exec_module(ops)

OUT = os.path.join(HERE, "..", "..", "figures")

def colours(E):
    _, D = ops.depths(E, 0)
    return [B1 if D[x] % 2 == 0 else Y1 for x in range(ops.size(E))]

def panel(ax, E, x0, title, red=(), rednodes=(), shift=0):
    assert ops.is_graceful(E), E
    n, col = ops.size(E), colours(E)
    red = {tuple(sorted(e)) for e in red}
    for a, b in ops.norm(E):
        c = ROOT if (a, b) in red else INK
        ax.add_patch(Arc((x0 + (a + b) / 2, 0), b - a, b - a, theta1=0, theta2=180, color=c, lw=2.2 if (a, b) in red else 1.3))
    for x in range(n):
        ax.scatter([x0 + x], [0], s=250, c=col[x], edgecolors=ROOT if x in rednodes else INK, linewidths=2.2 if x in rednodes else 1, zorder=3)
        ax.text(x0 + x, 0, str(x - shift).replace("-", "−"), ha="center", va="center", fontsize=8.5, zorder=4, color=INK)
    ax.text(x0 + (n - 1) / 2, -0.75, title, ha="center", va="top", fontsize=9, color=INK)
    return x0 + n - 1

def draw(name, before, after):
    """before: list of (tree, caption, red edges, red nodes); after: one such tuple"""
    assert ops.size(after[0]) <= 10, name
    items = list(before) + [after]
    width = sum(ops.size(t[0]) - 1 for t in items) + 2.2 * (len(items) - 1) + 1.2
    top = max(ops.size(t[0]) - 1 for t in items) / 2 + 0.3
    fig = plt.figure(figsize=(max(width * 0.42, 4), (top + 1.6) * 0.42))
    ax = fig.add_axes([0, 0, 1, 1])
    x = 0
    for i, (E, cap, red, rn) in enumerate(items):
        if i:
            mark = "→" if i == len(items) - 1 else "+"
            ax.text(x + 1.1, 0.4, mark, ha="center", va="center", fontsize=17, color=INK)
            x += 2.2
        x = panel(ax, E, x, cap, red, rn)
    ax.set_xlim(-0.6, x + 0.6); ax.set_ylim(-1.5, top); ax.set_aspect("equal"); ax.axis("off")
    fig.savefig(os.path.join(OUT, "ops_%s.png" % name), dpi=170); plt.close(fig)

def mirror_pic():
    """a new leaf at n on node 0, and the mirror image: a new leaf at -1 on node n-1, nothing renumbered"""
    P = [(0, 3), (1, 3), (1, 2)]
    right = good(ops.leaf_at_end(P, 0))                  # 0..4, no renumbering
    left = good(ops.leaf_at_end(P, 3))                   # 0..4; drawn shifted down by 1, so it reads -1..3
    assert ops.norm((a - 1, b - 1) for a, b in left) == ops.norm(P + [(-1, 3)])
    fig = plt.figure(figsize=(7, 2.1)); ax = fig.add_axes([0, 0, 1, 1])
    panel(ax, left, 0, "new node −1 on node 3", red=[(0, 4)], rednodes=(0,), shift=1)
    panel(ax, right, 6.5, "new node 4 on node 0", red=[(0, 4)], rednodes=(4,))
    ax.set_xlim(-0.6, 11.1); ax.set_ylim(-1.5, 2.3); ax.set_aspect("equal"); ax.axis("off")
    fig.savefig(os.path.join(OUT, "ops_leaf_mirror.png"), dpi=170); plt.close(fig)

def T(E, cap, red=(), rn=()): return (ops.norm(E), cap, red, rn)

def good(out):
    assert not isinstance(out, str), out
    return out

def main():
    P = [(0, 3), (1, 3), (1, 2)]                       # path of 4 nodes, alpha
    A6 = next(E for E in ops.all_labelled(6) if ops.is_alpha(E) and max(len(ops.nbrs(E, x)) for x in range(6)) == 3 and ops.flip_sides(E) not in (E, ops.flip(E)))
    draw("flip", [T(A6, "before")], T(good(ops.flip(A6)), "after: x → 5 − x"))
    draw("flip_sides", [T(A6, "before")], T(good(ops.flip_sides(A6)), "after: each side reversed"))
    r = good(ops.leaf_at_end(A6, 0))
    draw("leaf_at_end", [T(A6, "before", rn=(0,))], T(r, "after: new node 6", red=[(0, 6)], rn=(6,)))
    k = ops.boundary(A6)
    r = good(ops.leaves_at_gap(A6, 1, 2))
    draw("leaves_at_gap", [T(A6, "before", rn=(0, k + 1))],
         T(r, "after: 1 leaf on one, 2 on the other", red=[(0, 8), (k + 3, k + 1), (k + 3, k + 2)]))
    # sorted-gap insert: an example with the gap strictly inside
    E, g, v = next((E, g, v) for E in ops.all_labelled(6) for g in range(1, 6) for v in range(6)
                   if not ops.is_alpha(E) and not isinstance(ops.insert_leaf(E, g, v), str)
                   and sum(min(e) < g <= max(e) for e in E) >= 2)
    r = good(ops.insert_leaf(E, g, v)); nv = v + (v >= g)
    draw("insert_leaf", [T(E, "before: gap %d–%d, leaf for node %d" % (g - 1, g, v), rn=(v,))], T(r, "after", red=[(nv, g)], rn=(g,)))
    draw("remove_leaf", [T(r, "before", red=[(nv, g)], rn=(g,))], T(good(ops.remove_leaf(r, g)), "after: leaf gone, gap closed"))
    E, D = next((E, D) for E in ops.all_labelled(6) for D in itertools.combinations([x for x in range(6) if len(ops.nbrs(E, x)) == 1], 2)
                if not isinstance(ops.clone(E, D), str) and ops.nbrs(E, D[0]) != ops.nbrs(E, D[1]) and not ops.is_alpha(E))
    r = good(ops.clone(E, D))
    par = {p: ops.nbrs(E, p)[0] for p in D}
    order = []
    for x in range(6):
        if x in D: order += [(x, 1), (x, 0)] if par[x] > x else [(x, 0), (x, 1)]
        else: order.append((x, 0))
    pos = {key: i for i, key in enumerate(order)}
    draw("clone", [T(E, "before: leaves %d and %d" % D, rn=D)],
         T(r, "after: each has a copy beside it", red=[(pos[(p, 1)], pos[(par[p], 0)]) for p in D], rn=[pos[(p, 1)] for p in D]))
    E, x1, x2 = next((E, a, b) for E in ops.all_labelled(7) for a, b in itertools.combinations(range(7), 2)
                     if not isinstance(ops.remove_two(E, a, b), str) and isinstance(ops.remove_leaf(E, a), str)
                     and isinstance(ops.remove_leaf(E, b), str) and not ops.is_alpha(E))
    draw("remove_two", [T(E, "before: leaves %d and %d" % (x1, x2), rn=(x1, x2))], T(good(ops.remove_two(E, x1, x2)), "after"))
    E, e, f = next((E, e, (a, a + ops.length(e))) for E in ops.all_labelled(6) for e in E for a in range(6 - ops.length(e))
                   if ops.length(e) == 2 and a != min(e) and not isinstance(ops.jump(E, e, (a, a + 2)), str))
    draw("jump", [T(E, "before", red=[e])], T(good(ops.jump(E, e, f)), "after: that edge moved", red=[f]))
    E, u, v, m = next((E, u, v, list(m)) for E in ops.all_labelled(7) for u in range(7) for v in range(7)
                      for m in itertools.combinations(ops.nbrs(E, u), 2)
                      if len(ops.nbrs(E, u)) >= 3 and any(len(ops.nbrs(E, c)) > 1 for c in m) and not isinstance(ops.transfer(E, u, v, list(m)), str))
    draw("transfer", [T(E, "before: %d + %d = %d + %d" % (m[0], m[1], u, v), red=[(u, c) for c in m], rn=(u, v))],
         T(good(ops.transfer(E, u, v, m)), "after: both branches on %d" % v, red=[(v, c) for c in m], rn=(u, v)))
    E = next(E for E in ops.all_labelled(7) if not isinstance(ops.two_bracket_step(E), str)
             and len(set(ops.norm(E)) - set(ops.two_bracket_step(E))) == 2)
    r = good(ops.two_bracket_step(E))
    draw("two_bracket_step", [T(E, "before", red=sorted(set(ops.norm(E)) - set(r)), rn=(0,))], T(r, "after", red=sorted(set(r) - set(ops.norm(E))), rn=(0,)))
    E, Z = next((E, Z) for E in ops.all_labelled(7) for Z in itertools.combinations(range(1, 7), 3)
                if not isinstance(ops.loop_move(E, Z), str) and len(set(ops.loop_move(E, Z)) - set(ops.norm(E))) == 3)
    r = good(ops.loop_move(E, Z))
    draw("loop_move", [T(E, "before: Z = {%d, %d, %d}" % Z, red=sorted(set(ops.norm(E)) - set(r)), rn=Z)],
         T(r, "after: Z joined to 0", red=sorted(set(r) - set(ops.norm(E))), rn=Z))
    E, g, y, mv = next((E, g, y, [c]) for E in ops.all_labelled(6) for g in range(2, 5) for y in range(6) for c in ops.nbrs(E, y)
                       if len(ops.nbrs(E, y)) >= 3 and not isinstance(ops.gap_split(E, g, y, [c]), str))
    r = good(ops.gap_split(E, g, y, mv)); s = lambda x: x + (x >= g)
    draw("gap_split", [T(E, "before: split node %d, gap %d–%d" % (y, g - 1, g), red=[(y, mv[0])], rn=(y,))],
         T(r, "after: node %d takes the edge to %d" % (g, s(mv[0])), red=[(g, s(y)), (g, s(mv[0]))], rn=(g, s(y))))
    E = next(E for E in ops.all_labelled(5) if max(len(ops.nbrs(E, x)) for x in range(5)) == 3)
    draw("subdivide", [T(E, "before")], T(good(ops.subdivide(E)), "after: every edge has a middle node"))
    r = good(ops.double(P, (0, 1, 0)))
    pair = [(2 * f, 7 - 2 * f) for f in range(4)]
    draw("double", [T(P, "before: path of 4 nodes")], T(r, "after: red edges join the pairs", red=pair))
    B = [(0, 1), (0, 2)]
    x, y = next((x, y) for x in (1, 0) for y in range(3) if not isinstance(ops.join(P, x, B, y), str))
    r = good(ops.join(P, x, B, y)); xx = x if x <= 1 else x + 3
    draw("join", [T(P, "A (α), node %d" % x, rn=(x,)), T(B, "B, node %d" % y, rn=(y,))], T(r, "after: one new edge", red=[(xx, y + 2)]))
    A = P; B = [(0, 3), (0, 2), (0, 1)]
    r = good(ops.glue(A, 0, B, 0))
    draw("glue", [T(A, "A (α), node 0", rn=(0,)), T(B, "B, node 0", rn=(0,))], T(r, "after: the two nodes are one", rn=(1,)))
    H = [(0, 2), (1, 2)]; G = [(0, 2), (0, 1)]
    r = good(ops.copies(H, G, 0))
    cross = [(3 * i, 3 * j) for i, j in ops.norm(H)]          # H edges: copy i has its root on 3i
    draw("copies", [T(H, "H"), T(G, "G, node 0", rn=(0,))], T(r, "after: a copy of G at each node of H", red=cross))
    G = [(0, 3), (0, 2), (0, 1)]
    r = good(ops.two_copies(G, 2))
    draw("two_copies", [T(G, "G, node 2", rn=(2,))], T(r, "after: two copies and one edge", red=[e for e in r if ops.length(e) == 4]))
    As = [E for E in ops.all_labelled(3) if ops.is_alpha(E)]
    found = None
    for pieces in itertools.product(As + [P], As, As):
        for order in itertools.permutations(range(3)):
            for u, w, a, b in itertools.product(range(ops.size(pieces[0])), range(3), range(3), range(3)):
                for l1, l2 in ((1, 2), (2, 1)):
                    cuts = [(0, u, 1, w, l1), (1, a, 2, b, l2)]
                    out = ops.stack(list(pieces), list(order), cuts)
                    if not isinstance(out, str) and order == (1, 0, 2): found = (pieces, order, cuts, out); break
                if found: break
            if found: break
        if found: break
    pieces, order, cuts, out = found
    assert ops.size(out) <= 10
    joined = []
    ops.stack(list(pieces), list(order), cuts, joined)
    draw("stack", [T(pieces[i], "piece %d, node %s" % (i + 1, ", ".join(str(c[1] if c[0] == i else c[3]) for c in cuts if i in (c[0], c[2]))),
                    rn=[c[1] for c in cuts if c[0] == i] + [c[3] for c in cuts if c[2] == i]) for i in range(3)],
         T(out, "after: two new edges", red=joined))
    E = next(E for E in ops.all_labelled(4) if ops.is_alpha(E) and not isinstance(ops.twin_path2(E, 1), str))
    r = good(ops.twin_path2(E, 1)); mid = 3 + ops.boundary(E) + 2
    draw("twin_path2", [T(E, "tree, v = %d" % (ops.boundary(E) - 1), rn=(ops.boundary(E) - 1,))],
         T(r, "after: two copies, v to v by 2 edges", red=[e for e in r if mid in e], rn=(mid,)))
    H = [(0, 1)]
    r = good(ops.leaves_everywhere(H, (2, 2)))
    draw("leaves_everywhere", [T(H, "H, 2 leaves each")], T(r, "after", red=[e for e in r if e != (0, 5)], rn=(0, 5)))
    # part 3: what does not exist
    bad = [(0, 1), (0, 2), (0, 3)]
    draw("no_gap", [], T(bad, "no gap takes a new leaf on node 2", rn=(2,)))
    draw("no_removal", [], T([(0, 3), (0, 4), (1, 2), (2, 4)], "neither leaf can be deleted and the gap closed", rn=(1, 3)))
    spider_pic()
    mirror_pic()
    print("pictures written")

def spider_pic():
    """the two shapes with no labelling of a given kind, drawn as trees"""
    def tree(ax, pts, E, mark=None, cap=""):
        for a, b in E: ax.plot([pts[a][0], pts[b][0]], [pts[a][1], pts[b][1]], color=INK, lw=1.4, zorder=1)
        for i, (x, y) in enumerate(pts):
            ax.scatter([x], [y], s=170, c=ROOT if i == mark else B1, edgecolors=INK, zorder=3)
        ax.text(sum(p[0] for p in pts) / len(pts), min(p[1] for p in pts) - 0.5, cap, ha="center", va="top", fontsize=9)
    fig, axs = plt.subplots(1, 3, figsize=(9, 2.6))
    tree(axs[0], [(0, 0), (-1, .5), (-2, 1), (1, .5), (2, 1), (0, -1), (0, -2)],
         [(0, 1), (1, 2), (0, 3), (3, 4), (0, 5), (5, 6)], cap="no α-labelling at all")
    tree(axs[1], [(0, 0), (1, 0), (2, 0), (3, 0), (4, 0)], [(0, 1), (1, 2), (2, 3), (3, 4)], mark=2, cap="red node: no α-labelling puts 0 here")
    tree(axs[2], [(0, 0), (1, 0), (2, 0), (3, 0), (-1, .5), (-1, -.5)], [(0, 1), (1, 2), (2, 3), (0, 4), (0, 5)], mark=1,
         cap="red node: no graceful labelling puts 0 here")
    for ax in axs: ax.axis("off"); ax.set_xlim(-2.6, 4.6); ax.set_ylim(-2.9, 1.5); ax.set_aspect("equal")
    fig.tight_layout(); fig.savefig(os.path.join(OUT, "ops_no_such.png"), dpi=170); plt.close(fig)

if __name__ == "__main__": main()
