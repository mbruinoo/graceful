#!/usr/bin/env python3
"""Builds the README explainer figures from TikZ: writes figures/src/*.tex, compiles each to a multi-page PDF,
turns pages into PNG frames and (for animations) a cross-fading GIF.   python3 figures/make_readme_figs.py
Needs pdflatex or tectonic (fetched through nix if absent), pdftoppm and ImageMagick's convert."""
import itertools, os, random, shutil, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__)); SRC = os.path.join(HERE, "src"); os.makedirs(SRC, exist_ok=True)

PRE = r"""\documentclass[tikz,border=8pt]{standalone}
\definecolor{bad}{RGB}{200,40,40}
\tikzset{
  dot/.style={circle, fill=black, minimum size=2.6mm, inner sep=0pt},
  vertex/.style={circle, draw, thick, fill=white, minimum size=7.5mm, inner sep=0pt, font=\large},
  edge/.style={thick}, badedge/.style={very thick, bad},
  diff/.style={midway, fill=white, inner sep=2pt, font=\large},
  ttl/.style={font=\Large},
}
\begin{document}
"""
def layout(n, edges, root=0, dx=1.15, dy=1.25):
    """tidy top-down layout: leaves evenly spaced, parents centred over children"""
    adj = {i: [] for i in range(n)}
    for u, v in edges: adj[u].append(v); adj[v].append(u)
    pos = {}; nxt = [0.0]
    def go(v, p, d):
        ch = [c for c in adj[v] if c != p]
        if not ch: x = nxt[0]; nxt[0] += dx
        else:
            xs = [go(c, v, d + 1) for c in ch]; x = (xs[0] + xs[-1]) / 2
        pos[v] = (x, -d * dy); return x
    go(root, -1, 0)
    return pos
def page(body, box):
    (x0, y0, x1, y1) = box
    return "\\begin{tikzpicture}\n\\useasboundingbox (%.2f,%.2f) rectangle (%.2f,%.2f);\n%s\\end{tikzpicture}\n" % (x0, y0, x1, y1, body)
def draw(pos, edges, ox=0.0, labels=None, elabels=False, bad=(), style_nodes=True, eshow=None):
    s = ""
    for i, (u, v) in enumerate(edges):
        st = "badedge" if i in bad else "edge"
        lab = ""
        if elabels and labels and labels[u] is not None and labels[v] is not None and (eshow is None or abs(labels[u] - labels[v]) in eshow):
            col = "\\color{bad}\\bfseries " if i in bad else ""
            lab = " node[diff] {%s%d}" % (col, abs(labels[u] - labels[v]))
        s += "\\draw[%s] (%.2f,%.2f) -- (%.2f,%.2f)%s;\n" % (st, pos[u][0] + ox, pos[u][1], pos[v][0] + ox, pos[v][1], lab)
    for v, (x, y) in pos.items():
        if labels is None: s += "\\node[dot] at (%.2f,%.2f) {};\n" % (x + ox, y)
        else: s += "\\node[vertex] at (%.2f,%.2f) {%s};\n" % (x + ox, y, labels[v] if labels[v] is not None else "")
    return s
def centre(pos, cx):
    xs = [p[0] for p in pos.values()]; sh = cx - (min(xs) + max(xs)) / 2
    return {v: (x + sh, y) for v, (x, y) in pos.items()}
def graceful_labellings(n, edges, want, seed):
    R = random.Random(seed); out = []; perms = list(itertools.permutations(range(1, n + 1))); R.shuffle(perms)
    for p in perms:
        if sorted(abs(p[u] - p[v]) for u, v in edges) == list(range(1, n)): out.append(list(p))
        if len(out) == want: break
    return out
def almost(n, edges, seed):
    """a labelling with the numbers 1..n on the nodes in which exactly two edges share a difference"""
    R = random.Random(seed); perms = list(itertools.permutations(range(1, n + 1))); R.shuffle(perms)
    for p in perms:
        d = [abs(p[u] - p[v]) for u, v in edges]
        rep = [x for x in set(d) if d.count(x) == 2]
        if len(set(d)) == n - 2 and len(rep) == 1: return list(p), [i for i, x in enumerate(d) if x == rep[0]]

def tex(name, pages):
    open(os.path.join(SRC, name + ".tex"), "w").write(PRE + "".join(pages) + "\\end{document}\n")
def build(name, gif=None, hold=300, fade=6, holds=None):
    """compile src/name.tex; pages -> PNG; if gif: cross-fading GIF (hold in 1/100 s per frame, fade steps between)"""
    tecs = ["pdflatex", "-interaction=nonstopmode"] if shutil.which("pdflatex") else (["tectonic"] if shutil.which("tectonic") else
            ["nix", "--extra-experimental-features", "nix-command", "--extra-experimental-features", "flakes", "run", "nixpkgs#tectonic", "--"])
    subprocess.run(tecs + [name + ".tex"], cwd=SRC, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    pdf = os.path.join(SRC, name + ".pdf")
    if not gif:
        subprocess.run(["pdftoppm", "-png", "-r", "300", "-singlefile", pdf, os.path.join(HERE, name)], check=True)
    else:
        tmp = os.path.join(SRC, "_" + name); subprocess.run(["pdftoppm", "-png", "-r", "220", pdf, tmp], check=True)
        frames = sorted(f for f in os.listdir(SRC) if f.startswith("_" + name + "-") and f.endswith(".png"))
        fr = [os.path.join(SRC, f) for f in frames]; cmd = ["convert", "-loop", "0"]
        for i, f in enumerate(fr):
            nx = fr[(i + 1) % len(fr)]
            cmd += ["-delay", str(holds[i] if holds else hold), f]
            if fade and (gif != "once" or i + 1 < len(fr)): cmd += ["(", "-delay", "7", f, nx, "-morph", str(fade), "-delete", "0,-1", ")"]
        cmd += ["-layers", "Optimize", os.path.join(HERE, name + ".gif")]
        subprocess.run(cmd, check=True)
        for f in fr: os.remove(f)
    for ext in (".pdf", ".aux", ".log"):
        p = os.path.join(SRC, name + ext)
        if os.path.exists(p): os.remove(p)
    print("built", name + (".gif" if gif else ".png"))

# 1. Trees / Not Trees ------------------------------------------------------------------------------------------
T = [ (7, [(0,1),(0,2),(1,3),(1,4),(2,5),(2,6)]),
      (5, [(0,1),(1,2),(2,3),(1,4)]),
      (7, [(0,1),(0,2),(0,3),(0,4),(0,5),(0,6)]),
      (8, [(0,1),(0,2),(1,3),(1,4),(4,5),(2,6),(6,7)]) ]
# not-trees: (n, tree edges, extra edges, indices of red edges in tree part) ; last one is a plain loop
N = [ (7, [(0,1),(0,2),(1,3),(1,4),(2,5),(2,6)], [(4,5)]),
      (6, [(0,1),(0,2),(1,3),(2,4),(2,5)], [(1,2)]),
      (7, [(0,1),(0,2),(0,3),(1,4),(2,5),(3,6)], [(4,5)]),
      None ]
import math
def cycle_edges(n, edges, extra):
    adj = {i: [] for i in range(n)}
    for i, (u, v) in enumerate(edges): adj[u].append((v, i)); adj[v].append((u, i))
    a, b = extra; par = {a: (None, None)}; st = [a]
    while st:
        x = st.pop()
        for y, i in adj[x]:
            if y not in par: par[y] = (x, i); st.append(y)
    red = set(); x = b
    while par[x][0] is not None: red.add(par[x][1]); x = par[x][0]
    return red
pages = []; BOX = (-0.6, -4.3, 13.6, 1.5)
for k in range(4):
    n, e = T[k]; pos = centre(layout(n, e), 3.2)
    body = "\\node[ttl] at (3.2,1.0) {Trees};\n\\node[ttl] at (9.8,1.0) {Not Trees};\n" + draw(pos, e)
    if N[k]:
        n2, e2, ex = N[k]; pos2 = centre(layout(n2, e2), 9.8); red = cycle_edges(n2, e2, ex[0])
        body += draw(pos2, e2, bad=red).replace("\\node[dot]", "%%N\\node[dot]")
        for (u, v) in ex: body += "\\draw[badedge] (%.2f,%.2f) -- (%.2f,%.2f);\n" % (pos2[u][0], pos2[u][1], pos2[v][0], pos2[v][1])
        body = "\n".join(l[3:] if l.startswith("%%N") else l for l in body.split("\n"))
        # redraw dots on top
        body += "".join("\\node[dot] at (%.2f,%.2f) {};\n" % p for p in pos2.values())
    else:
        pts = [(9.8 + 1.6 * math.cos(math.pi / 2 + 2 * math.pi * i / 6), -1.45 + 1.6 * math.sin(math.pi / 2 + 2 * math.pi * i / 6)) for i in range(6)]
        for i in range(6): body += "\\draw[badedge] (%.2f,%.2f) -- (%.2f,%.2f);\n" % (pts[i] + pts[(i + 1) % 6])
        body += "".join("\\node[dot] at (%.2f,%.2f) {};\n" % p for p in pts)
    pages.append(page(body, BOX))
tex("trees_not_trees", pages); build("trees_not_trees", gif="loop")

# 2. Gracefully labelling a tree: node numbers one at a time, then edge differences one at a time ---------------
n6, e6 = 6, [(0,1),(0,2),(0,3),(1,4),(1,5)]
# among all graceful labellings pick one where an edge gets fixed as early and as often as possible
def steps_with_edge(L): return [k for k in range(2, n6 + 1) if any((L[u] == k and L[v] < k) or (L[v] == k and L[u] < k) for u, v in e6)]
lab6 = max(graceful_labellings(n6, e6, 10 ** 9, 3), key=lambda L: (len(steps_with_edge(L)), -sum(steps_with_edge(L))))
pos6 = centre(layout(n6, e6, dx=1.6, dy=1.9), 3.6); BOX2 = (-0.4, -5.2, 7.6, 0.6)
t2 = "\\node[font=\\normalsize\\itshape] at (3.6,-4.8) {Gracefully labelling a tree};\n"
pg2 = []; holds2 = []
def done(k): return {abs(lab6[u] - lab6[v]) for u, v in e6 if lab6[u] <= k and lab6[v] <= k}   # edges with both ends numbered
pg2.append(page(t2 + draw(pos6, e6, labels=[None] * n6), BOX2)); holds2.append(120)
for k in range(1, n6 + 1):
    part = [x if x <= k else None for x in lab6]
    pg2.append(page(t2 + draw(pos6, e6, labels=part, elabels=True, eshow=done(k - 1)), BOX2)); holds2.append(70)       # the number goes on
    if done(k) != done(k - 1): pg2.append(page(t2 + draw(pos6, e6, labels=part, elabels=True, eshow=done(k)), BOX2)); holds2.append(90)  # ...and fixes an edge
holds2[-1] = 350
tex("labelling", pg2); build("labelling", gif="loop", holds=holds2, fade=2)

# 3. three nodes --------------------------------------------------------------------------------------------------
p3 = {0: (1.3, 0), 1: (0, -1.9), 2: (2.6, -1.9)}; e3 = [(0, 1), (0, 2)]; BOX3 = (-0.7, -2.6, 3.3, 0.7)
tex("three_unlabelled", [page(draw(p3, e3, labels=[None] * 3), BOX3)]); build("three_unlabelled")
tex("three_labelled", [page(draw(p3, e3, labels=[1, 2, 3], elabels=True), BOX3)]); build("three_labelled")

# 4. eight nodes: two graceful labellings and one that is not --------------------------------------------------
n8, e8 = 8, [(0,1),(0,2),(0,3),(1,4),(1,5),(3,6),(6,7)]
g = graceful_labellings(n8, e8, 2, 5); a, badi = almost(n8, e8, 11); pos8 = centre(layout(n8, e8, dx=1.7, dy=1.9), 3.9); BOX8 = (-0.4, -6.5, 8.2, 1.5)
pg = [page("\\node[ttl] at (3.9,1.0) {%s};\n" % t + draw(pos8, e8, labels=L, elabels=True, bad=b), BOX8) for t, L, b in (("Graceful", g[0], ()), ("Graceful", g[1], ()), ("Not Graceful", a, badi))]
tex("eight", pg); build("eight", gif="loop", hold=150, fade=4)
