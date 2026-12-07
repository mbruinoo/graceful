# Animated picture for JUMP.md sections 7-8: a stuck placement, every single-bracket jump tried in turn (red = fails),
# then a route of jumps through other trees that reaches a placement of the same tree with a removable leaf.
import sys, itertools
from collections import defaultdict
from PIL import Image, ImageDraw, ImageFont
from core import tree, leaves, defect
from sametree import canon, free
n = int(sys.argv[1]); m = n - 1
def E(pos): return tuple((pos[d - 1], pos[d - 1] + d) for d in range(1, m + 1))
byshape = defaultdict(list)
for pos in itertools.product(*[range(n - d) for d in range(1, m + 1)]):
    if tree(E(pos), n): byshape[canon(E(pos), n)].append(pos)
def pick():
    for shape, P in byshape.items():
        N = len(P); par = list(range(N))
        def f(x):
            while par[x] != x: par[x] = par[par[x]]; x = par[x]
            return x
        fr = [free(E(p), n) for p in P]
        for i in range(N):
            for j in range(i + 1, N):
                if sum(a != b for a, b in zip(P[i], P[j])) == 1: par[f(i)] = f(j)
        comp = defaultdict(list)
        for i in range(N): comp[f(i)].append(i)
        for c in comp.values():
            if any(fr[i] for i in c) or len(c) < 2: continue
            for i in c:
                for j in range(N):
                    if not fr[j]: continue
                    idx = [d for d in range(m) if P[i][d] != P[j][d]]
                    if len(idx) != 3: continue
                    for order in itertools.permutations(idx):
                        cur = list(P[i]); route = []
                        for d in order:
                            cur[d] = P[j][d]; route.append((d, tuple(cur)))
                        if all(tree(E(p), n) for d, p in route): return shape, P[i], route
P0 = pick(); shape, start, route = P0
W, H, L, R, base = 900, 520, 70, 70, 400; step = (W - L - R) / m
try:
    F = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 20); Fb = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 22); Fs = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 16)
except Exception: F = Fb = Fs = ImageFont.load_default()
RED, BLACK, GREY, GREEN = (200, 30, 30), (20, 20, 20), (170, 170, 170), (20, 120, 60)
def X(i): return L + i * step
def frame(pos, moved=None, colour=BLACK, title="", sub="", tally="", ghost=None, rednodes=()):
    im = Image.new("RGB", (W, H), (255, 255, 255)); d = ImageDraw.Draw(im)
    d.text((L, 18), title, font=Fb, fill=colour); d.text((L, 50), sub, font=F, fill=BLACK); d.text((L, H - 40), tally, font=Fs, fill=(90, 90, 90))
    d.line([X(0), base, X(m), base], fill=BLACK, width=2)
    def arc(a, ln, col, w):
        h = 26 + 32 * ln; d.arc([X(a), base - h, X(a + ln), base + h], 180, 360, fill=col, width=w)
    if ghost is not None: arc(ghost[1], ghost[0], GREY, 2)
    for ln in range(m, 0, -1):
        if moved is not None and ln == moved + 1: continue
        arc(pos[ln - 1], ln, BLACK, 3)
    if moved is not None: arc(pos[moved], moved + 1, colour, 5)
    for i in range(n):
        c = RED if i in rednodes else BLACK
        d.ellipse([X(i) - 7, base - 7, X(i) + 7, base + 7], fill=c); d.text((X(i) - 6, base + 14), str(i), font=F, fill=c)
    return im
frames = []; dur = []
def add(im, t): frames.append(im); dur.append(t)
add(frame(start, title="A stuck placement", sub="No leaf can be removed. Try moving one bracket at a time."), 2200)
tried = same = other = nott = 0
for d0 in range(m):
    for p in range(n - d0 - 1):
        if p == start[d0]: continue
        q = list(start); q[d0] = p; q = tuple(q); tried += 1; g = (d0 + 1, start[d0])
        if not tree(E(q), n):
            nott += 1
            import networkx as nx
            G = nx.Graph(); G.add_nodes_from(range(n)); G.add_edges_from(E(q)); comps = sorted(nx.connected_components(G), key=len)
            bad = set().union(*comps[:-1]) if len(comps) > 1 else set()
            t, s = "Fails: not a tree", "The red points are cut off."
        elif canon(E(q), n) != shape:
            other += 1; bad = (); t, s = "Fails: a different tree", "Still a tree, but not the same shape."
        else:
            same += 1; bad = (); t, s = ("Same tree, still stuck", "No leaf can be removed here either.") if not free(E(q), n) else ("Same tree, free", "")
        add(frame(q, d0, RED, t, s, f"tried {tried}   not a tree {nott}   different tree {other}   same tree but still stuck {same}", g, bad), 420)
add(frame(start, title=f"All {tried} single moves fail", sub=f"{nott} break the tree, {other} change its shape, {same} stay stuck.", tally="Inside this one tree, single moves lead nowhere."), 3200)
prev = start
for k, (d0, q) in enumerate(route):
    last = k == len(route) - 1
    t = "Through another tree: step %d of %d" % (k + 1, len(route)) if not last else "Back at the same tree, and now free"
    s = "A different tree shape, used as a stepping stone." if not last else "A leaf can now be removed."
    add(frame(q, d0, GREEN if last else BLACK, t, s, "Three single moves, passing through two other trees.", (d0 + 1, prev[d0])), 2000 if not last else 4000); prev = q
frames[0].save(sys.argv[2], save_all=True, append_images=frames[1:], duration=dur, loop=0, optimize=True)
frames[0].save(sys.argv[2].replace('.gif', '_first.png')); frames[5].save(sys.argv[2].replace('.gif', '_try.png')); frames[-1].save(sys.argv[2].replace('.gif', '_last.png'))
print("start", start, "route", route, "frames", len(frames), "tried", tried, nott, other, same)
