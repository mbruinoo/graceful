"""Shared pieces for the glossary pictures: the definitions as code (graceful, comes off alone, ready, ...) and the
drawing of trees and lines in the style of src/figs/glossary.py. Used by glossary_*.py in this folder.
A line is a dict node -> slot (slots 0..N) with an edge list; every edge is an arc whose length is the slot difference."""
import itertools, os
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Arc, FancyBboxPatch
plt.rcParams["font.family"] = ["Inter", "DejaVu Sans"]
INK, ROOT, BLUE, GREEN, AMBER, GREY = "#1f2933", "#c2410c", "#1d4ed8", "#0f766e", "#b45309", "#9aa5b1"
Y1, B1, G1, PALE = "#fde68a", "#bfdbfe", "#bbf7d0", "#e5e7eb"

# ---------- trees ----------
def parse(name):
    """tree name in brackets -> edge list, root 0, nodes in reading order"""
    E, st, k = [], [], 0
    for c in name:
        if c == "(":
            if st: E.append((st[-1], k))
            st.append(k); k += 1
        elif c == ")": st.pop()
    assert not st
    return E
def nodes(E): return sorted({x for e in E for x in e})
def nbrs(E, x): return [a if b == x else b for a, b in E if x in (a, b)]
def deg(E, x): return len(nbrs(E, x))
def leaves(E): return [x for x in nodes(E) if deg(E, x) == 1]
def is_tree(E, V=None):
    V = V if V is not None else nodes(E)
    if len(E) != len(V) - 1: return False
    seen, st = {V[0]}, [V[0]]
    while st:
        for y in nbrs(E, st.pop()):
            if y not in seen: seen.add(y); st.append(y)
    return len(seen) == len(V)
def spider(*legs):
    E, k = [], 1
    for L in legs:
        p = 0
        for _ in range(L): E.append((p, k)); p = k; k += 1
    return E
def parent_map(E, r=0):
    P, st = {r: None}, [r]
    while st:
        x = st.pop()
        for y in nbrs(E, x):
            if y not in P: P[y] = x; st.append(y)
    return P
def below(E, x, r=0):
    P = parent_map(E, r); out = {x}; ch = True
    while ch:
        ch = False
        for y, p in P.items():
            if p in out and y not in out: out.add(y); ch = True
    return out
def canon(E, r):
    def f(x, p): return "(" + "".join(sorted(f(y, x) for y in nbrs(E, x) if y != p)) + ")"
    return f(r, None)
def same_tree(E, F):
    a = canon(E, nodes(E)[0]); return any(canon(F, x) == a for x in nodes(F))

# ---------- lines ----------
def L(f, e): return abs(f[e[0]] - f[e[1]])
def graceful(f, E):
    n = len(f)
    return sorted(f.values()) == list(range(n)) and sorted(L(f, e) for e in E) == list(range(1, n))
def lines(E, fix=None):
    """all graceful lines of the tree E (nodes 0..N), optionally with some nodes on fixed slots; longest arc first"""
    V = nodes(E); N = len(V) - 1; fix = fix or {}
    P = parent_map(E, V[0]); order = list(P)
    f, used, ln = {}, set(), set()
    def go(i):
        if i == len(order): yield dict(f); return
        x = order[i]; p = P[x]
        for s in ([fix[x]] if x in fix else range(N + 1)):
            if s in used or (x not in fix and s in fix.values()): continue
            if p is not None:
                d = abs(s - f[p])
                if d in ln: continue
                ln.add(d)
            f[x] = s; used.add(s)
            yield from go(i + 1)
            del f[x]; used.discard(s)
            if p is not None: ln.discard(d)
    yield from go(0)
def over(f, e, s):
    a, b = sorted((f[e[0]], f[e[1]])); return a < s < b
def remove(f, E, D):
    """take the leaves D off and close the gaps"""
    D = set(D); keep = sorted(s for x, s in f.items() if x not in D)
    return {x: keep.index(s) for x, s in f.items() if x not in D}, [e for e in E if not D & set(e)]
def alone(f, E, y): return deg(E, y) == 1 and graceful(*remove(f, E, [y]))
def together(f, E, D): return graceful(*remove(f, E, D))
def true_pair(f, E, y, z): return together(f, E, [y, z]) and not alone(f, E, y) and not alone(f, E, z)
def clean(f, E, D):
    """README 29: every arc passes over as many nodes of D as D has arcs shorter than it"""
    dl = [L(f, (y, nbrs(E, y)[0])) for y in D]
    return all(sum(over(f, e, f[y]) for y in D) == sum(d < L(f, e) for d in dl) for e in E)
def insert(f, E, p, s, new):
    """open slot s (slots >= s move up one), new leaf there, on node p"""
    g = {x: t + (t >= s) for x, t in f.items()}; g[new] = s
    return g, E + [(p, new)]
def ready_slots(f, E, p):
    return [s for s in range(len(f) + 1) if graceful(*insert(f, E, p, s, "new"))]
def throat(f, E):
    """the gap t (between slots t-1 and t) that every arc passes over, or None"""
    for t in range(1, len(f)):
        if all(min(f[a], f[b]) < t <= max(f[a], f[b]) for a, b in E): return t
    return None
def shadow(f, E, g): return [e for e in E if min(f[e[0]], f[e[1]]) < g <= max(f[e[0]], f[e[1]])]
def sorted_gap(f, E, g):
    s = sorted((L(f, e) for e in shadow(f, E, g)), reverse=True); N = len(f) - 1
    return s == list(range(N, N - len(s), -1))
def zigzag(n): return [i // 2 if i % 2 == 0 else n - 1 - i // 2 for i in range(n)]
def pi(f, E, v):
    P = parent_map(E, v); return {f[x]: abs(f[x] - f[P[x]]) for x in f if x != v}
def cycles(p):
    seen, out = set(), []
    for a in sorted(p):
        if a in seen: continue
        c = [a]; seen.add(a)
        while p[c[-1]] not in seen: c.append(p[c[-1]]); seen.add(c[-1])
        out.append(c)
    return out

# ---------- drawing ----------
def node(a, x, y, text="", fc="white", s=400, ec=INK, fs=11, lw=1.5, ls="-"):
    dark = fc in (ROOT, BLUE, GREEN, AMBER, INK)
    a.scatter([x], [y], s=s, color=fc, edgecolor=ec, lw=lw, ls=ls, zorder=3)
    a.text(x, y, str(text), ha="center", va="center", fontsize=fs, color="white" if dark else INK, zorder=4)
def arc(a, lo, hi, col=INK, lw=1.6, ls="-", text=None, dx=0, y0=0, sg=1):
    d = hi - lo
    a.add_patch(Arc(((lo + hi) / 2, y0), d, d * 0.9, theta1=0 if sg > 0 else 180, theta2=180 if sg > 0 else 360, color=col, lw=lw, ls=ls, zorder=2))
    t = str(d) if text is None else text
    if t: a.text((lo + hi) / 2 + dx, y0 + sg * (d * 0.45 + 0.07), t, ha="center", va="bottom" if sg > 0 else "top", fontsize=10, color=col,
                 bbox=dict(fc="white", ec="none", pad=0.6), zorder=2.5)
def line(a, f, E, nc=None, ec=None, title="", cap="", capcol=INK, gaps=(), top=None, names=None, dash=(), h=None, thin=False, room=1, text=None):
    """nc: node -> fill, ec: edge -> colour, gaps: list of (g, colour, text), names: node -> letter under the slot"""
    nc, ec = nc or {}, ec or {}
    N = max(f.values()); top = top if top is not None else N; H = h or max([L(f, e) for e in E] + [2]) * 0.45 + 0.75
    a.plot([-0.45, N + 0.45], [0, 0], color=GREY, lw=1, zorder=1)
    for e in E:
        c = ec.get(e, ec.get((e[1], e[0]), INK)); lo, hi = sorted((f[e[0]], f[e[1]]))
        arc(a, lo, hi, c, 2.3 if c != INK else 1.6, "--" if e in dash else "-", None if text is None else text.get(e))
    for x, s in f.items(): node(a, s, 0, s, nc.get(x, "white"))
    low = -0.42
    if names:
        for x, t in names.items():
            if x in f: a.text(f[x], -0.42, t, ha="center", va="top", fontsize=10, color=INK, style="italic")
        low = -0.85
    for g, col, t in gaps:
        a.plot([g - 0.5] * 2, [-0.45, H - 0.45], color=col, lw=1.6, ls=":", zorder=1.5)
        if t: a.text(g - 0.5, low - 0.1, t, ha="center", va="top", fontsize=9.5, color=col); 
    if any(t for _, _, t in gaps): low -= 0.55
    n = cap.count("\n") + 1 if cap else 0
    if cap: a.text(top / 2, low - 0.15, cap, ha="center", va="top", fontsize=10, color=capcol)
    a.set_title(title, fontsize=11.5, color=INK)
    a.set_xlim(-0.75, top + 0.75); a.set_ylim(low - 0.2 - 0.42 * n * room, H); a.set_aspect("equal"); a.axis("off")
def layout(E, r=0):
    P = parent_map(E, r); pos, nx = {}, [0]
    ch = {x: [y for y in P if P[y] == x] for x in P}
    def go(x, d):
        if not ch[x]: pos[x] = (nx[0], -d); nx[0] += 1
        else:
            for y in ch[x]: go(y, d + 1)
            pos[x] = (sum(pos[y][0] for y in ch[x]) / len(ch[x]), -d)
    go(r, 0); return pos
def tree(a, E, lab=None, nc=None, ec=None, title="", cap="", r=0, pos=None, sx=1.0, capcol=INK, s=430, pad=0.7, room=1):
    pos = pos or {x: (p[0] * sx, p[1]) for x, p in layout(E, r).items()}; nc, ec = nc or {}, ec or {}
    for u, w in E:
        c = ec.get((u, w), ec.get((w, u), INK))
        a.plot([pos[u][0], pos[w][0]], [pos[u][1], pos[w][1]], color=c, lw=2.8 if c != INK else 1.6, zorder=1)
    for x, (px, py) in pos.items(): node(a, px, py, lab[x] if lab else "", nc.get(x, "white"), s=s)
    xs, ys = [p[0] for p in pos.values()], [p[1] for p in pos.values()]
    n = cap.count("\n") + 1 if cap else 0
    if cap: a.text((min(xs) + max(xs)) / 2, min(ys) - 0.5, cap, ha="center", va="top", fontsize=10, color=capcol)
    a.set_xlim(min(xs) - pad, max(xs) + pad); a.set_ylim(min(ys) - 0.55 - 0.36 * n * room, max(ys) + 0.5); a.set_aspect("equal"); a.axis("off")
    a.set_title(title, fontsize=11.5, color=INK); return pos
def fig(k=1, w=6.4, h=3.6, ratios=None, rows=1):
    f, ax = plt.subplots(rows, k, figsize=(w, h), gridspec_kw={"width_ratios": ratios} if ratios else None, squeeze=False)
    return f, (ax[0] if rows == 1 else ax)
def save(f, name, title=None):
    if title: f.suptitle(title, fontsize=13, color=INK)
    f.tight_layout(); p = f"figures/gloss_{name}.png"
    f.savefig(p, dpi=150, bbox_inches="tight", facecolor="white"); plt.close(f); print(p)
def run(funcs):
    """python3 file.py [name ...]: draw all pictures, or only the named ones"""
    import sys
    want = sys.argv[1:]; bad = False
    for g in funcs:
        if want and g.__name__ not in want: continue
        try: g()
        except Exception as e:
            import traceback; bad = True; print("FAILED", g.__name__, repr(e), traceback.extract_tb(e.__traceback__)[-1].lineno)
    if bad: sys.exit(1)
def show(f, E, names=None):
    """the arcs as text, longest first (for the captions and for checking by eye)"""
    return " ".join(f"{min(f[a], f[b])}-{max(f[a], f[b])}" for a, b in sorted(E, key=lambda e: -L(f, e)))
