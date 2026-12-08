# trygif.py : work-in-progress film.  For n about 25, 50, 100: take an actual tree and apply a rule to it,
# one leaf per frame (~70 ms).  Left = the target tree (grey = not placed yet), right = the bracket picture.
# A build that runs out of legal moves stops where it stops and is marked STUCK.
#
# Rules shown
#   two-pointer walk  (../band2/recipe.py)   on leafy trees whose inner vertices form a star  [README §15, Proved]
#   one conveyor belt (../walk/walk.py logic) on a regular lobster, a random leafy lobster, a random leafy tree
#       -- every start (X, r, Ds, priority) is tried; the film shows the first that finishes, else the one that
#          places the most vertices before stopping.
# Every frame is re-checked: bracket lengths 1..m each used once; every belt insertion is checked by Lemma IC.
#
# Usage: python3 trygif.py [out.gif] [seed]
import sys, os, math, random, collections
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', 'walk')); sys.path.insert(0, os.path.join(HERE, '..', 'band2'))
from walk import rooted, height, subsize, PRIOS
from conv import insert, Illegal
from gen import leafy
import recipe
from PIL import Image, ImageDraw, ImageFont

OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, 'try_25_50_100.gif')
SEED = int(sys.argv[2]) if len(sys.argv) > 2 else 1
SIZES = (25, 50, 100)

# ---------------------------------------------------------------- one-belt attempt that keeps its partial run
def attempt(adj, X, Ds, r, prio):
    par, ch, order = rooted(adj, X)
    info = {'ch': ch, 'h': height(ch, order), 's': subsize(ch, order)}
    sided = isinstance(prio, tuple); keys = {'a': PRIOS[prio[0]], 'b': PRIOS[prio[1]]} if sided else None
    key = keys['a'] if sided else PRIOS[prio]
    isinner = {v: len(adj[v]) > 1 for v in adj}
    pend = {v: sorted((w for w in ch[v] if isinner[w]), key=lambda w: key(info, w)) for v in adj}
    leafs = {v: [w for w in ch[v] if not isinner[w]] for v in adj}
    leafleft = {v: len(leafs[v]) for v in adj}
    if not (2 * r - 1 <= Ds <= len(adj[X])) or r < 1: return 'seed', None
    leafleft[X] -= Ds - (2 * r - 1)
    if leafleft[X] < 0: return 'seed', None
    slot = lambda p: [p, None, False, None]
    starL = [slot(X) for _ in range(r - 1)]; starR = [slot(X) for _ in range(r)]
    Xs = [None, X, False, None]
    lists = {'a': [Xs] + starL, 'b': list(starR)}; ptr = {'a': 0, 'b': 0}
    moves = []
    ninner = sum(isinner.values()); nfed = [0]
    remaining = {v: len(ch[v]) for v in adj}; remaining[X] = len(adj[X]) - Ds
    if remaining[X] == 0: Xs[2] = True; nfed[0] += 1
    def resolve_leaf(s):
        p = s[0]
        if leafleft[p] <= 0: return False
        leafleft[p] -= 1; s[1] = ('leaf', p); return True
    def run():
        side = 'a' if remaining[X] > 0 else 'b'; steps = 0
        while True:
            steps += 1
            if steps > 4 * len(adj): return 'loop'
            s = lists[side][ptr[side]]
            if s[1] is None:
                p = s[0]
                if not pend[p]: return 'leaf'
                s[1] = pend[p].pop(min(range(len(pend[p])), key=lambda i: keys[side](info, pend[p][i])) if sided else 0)
            V = s[1]
            if isinstance(V, tuple): return 'leaf'
            c = remaining[V]
            if c == 0: return 'stall'
            other = 'b' if side == 'a' else 'a'; O = lists[other]
            for _ in range(c):
                ns = slot(V); O.append(ns); moves.append((side, ns))
            remaining[V] = 0; s[2] = True; nfed[0] += 1
            for j in range(ptr[other], ptr[other] + c):
                t = O[j]
                if t[2]: continue
                if t[1] is None:
                    if not resolve_leaf(t): return 'skip'
                elif not isinstance(t[1], tuple) and remaining[t[1]] > 0: return 'skip'
            ptr[other] += c
            if nfed[0] == ninner: break
            side = other
        for Lx in lists.values():
            for t in Lx:
                if t[1] is None and t[0] is not None and not resolve_leaf(t): return 'end'
        if any(pend[v] for v in adj) or any(leafleft[v] for v in adj): return 'end'
        return 'ok'
    status = run()
    return status, dict(X=X, Ds=Ds, r=r, starL=starL, starR=starR, moves=moves, leafs=leafs, ch=ch, placed=Ds + 1 + len(moves))

def realize(st):
    """Turn a (possibly partial) run into real placements: list of (P, lab, newvertex).  Slots the run never
    resolved get any child of their parent that is still free (leaves first)."""
    X, Ds, r = st['X'], st['Ds'], st['r']
    allslots = st['starL'] + st['starR'] + [t for _, t in st['moves']]
    used = set(t[1] for t in allslots if t[1] is not None and not isinstance(t[1], tuple))
    free_leaf = {v: list(L) for v, L in st['leafs'].items()}
    def take(p, leaf_only=False):
        if free_leaf[p]: return free_leaf[p].pop()
        assert not leaf_only
        for w in st['ch'][p]:
            if w not in used and w not in st['leafs'][p]: used.add(w); return w
        raise AssertionError('no child left')
    extras = [take(X, True) for _ in range(2 * r, Ds + 1)]
    for t in allslots:                       # resolved first, so leaves promised to them are kept
        if t[1] is not None: t[3] = take(t[1][1], True) if isinstance(t[1], tuple) else t[1]
    for t in allslots:
        if t[3] is None: t[3] = take(t[0])
    seed = [None] * (Ds + 1)
    for i in range(1, r): seed[i] = st['starL'][i - 1][3]
    for i in range(r): seed[2 * r - 1 - i] = st['starR'][i][3]
    for i in range(2 * r, Ds + 1): seed[i] = extras[i - 2 * r]
    states = []
    for j in range(1, Ds + 1): states.append(([(0, i) for i in range(1, j + 1)], [X] + seed[1:j + 1], seed[j]))
    P, lab = states[-1][0], states[-1][1]; g = r
    for side, t in st['moves']:
        P, lab, r2 = insert(P, lab, g, g - r if side == 'a' else g + r - 1, t[3])   # Lemma IC checked inside
        assert r2 == r
        if side == 'b': g += 1
        states.append((P, lab, t[3]))
    return states

def best_belt(adj, sided=False):
    best = None; tried = 0; plist = list(PRIOS) + ([(a, b) for a in PRIOS for b in PRIOS if a != b] if sided else [])
    for X in sorted(adj, key=lambda v: -len(adj[v]))[:6]:
        d = len(adj[X])
        if d < 3: continue
        for r in range(2, (d + 1) // 2 + 1):
            for Ds in range(2 * r - 1, d + 1):
                for p in plist:
                    stt, st = attempt(adj, X, Ds, r, p); tried += 1
                    if st is None: continue
                    if stt == 'ok': return 'ok', st, tried
                    if best is None or st['placed'] > best[1]['placed']: best = (stt, st)
    return (best[0], best[1], tried) if best else ('seed', None, tried)

def two_pointer(sizes):
    lab, E, leaves = recipe.simulate(sizes, 1)
    nb = sorted([v for v in lab if ('c', v) in E], key=lambda v: lab[v])
    order = ['c'] + nb + leaves
    adj = collections.defaultdict(list)
    for a, b in E: adj[a].append(b); adj[b].append(a)
    states = []
    for step in range(2, len(order) + 1):
        pres = sorted(order[:step], key=lambda v: lab[v]); rank = {v: i for i, v in enumerate(pres)}
        P = [tuple(sorted((rank[a], rank[b]))) for a, b in E if a in rank and b in rank]
        states.append((P, pres, order[step - 1]))
    return dict(adj), states

def reg_lobster(S, p, lS, lP):
    adj = {}; nxt = [0]
    def new():
        v = nxt[0]; nxt[0] += 1; adj[v] = []; return v
    def link(a, b): adj[a].append(b); adj[b].append(a)
    spine = [new() for _ in range(S)]
    for i in range(S - 1): link(spine[i], spine[i + 1])
    for v in spine:
        for _ in range(lS): link(v, new())
        for _ in range(p):
            q = new(); link(v, q)
            for _ in range(lP): link(q, new())
    return adj

# ---------------------------------------------------------------- layout and drawing
def layout(adj):
    deg = {v: len(adj[v]) for v in adj}; live = set(adj); layer = [v for v in adj if deg[v] <= 1]
    while len(live) > 2:
        nxt = []
        for v in layer:
            live.discard(v)
            for w in adj[v]:
                if w in live:
                    deg[w] -= 1
                    if deg[w] == 1: nxt.append(w)
        layer = nxt
    root = max(live, key=lambda v: len(adj[v]))
    par, ch, order = rooted(adj, root)
    wt = {}
    for v in reversed(order): wt[v] = max(1, sum(wt[w] for w in ch[v]))
    depth = {root: 0}
    for v in order:
        for w in ch[v]: depth[w] = depth[v] + 1
    D = max(depth.values()); pos = {}
    def place(v, a0, a1):
        rad = depth[v] / D
        if not ch[v] and v != root: rad -= 0.35 / D * 0
        mid = (a0 + a1) / 2; pos[v] = (rad * math.cos(mid), rad * math.sin(mid)); a = a0
        for w in sorted(ch[v], key=lambda w: (len(ch[w]) == 0, w)):
            span = (a1 - a0) * wt[w] / wt[v]; place(w, a, a + span); a += span
    sys.setrecursionlimit(10000); place(root, 0, 2 * math.pi)
    return pos

SS = 2; W, H = 1080, 600; OW, OH = 864, 480
F = lambda s, bold=False: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf' % ('-Bold' if bold else ''), s * SS)
BLUE, RED, YEL, GREY, INK, GREEN = '#30638e', '#d1495b', '#edae49', '#d4d8de', '#222222', '#2a9d5c'
WHY = {'leaf': 'the next slot on the belt has to branch, but its parent has only leaves left to put there',
       'skip': 'the belt moved past a vertex before that vertex got its own leaves',
       'stall': 'the belt reached a vertex with nothing left to feed while the tree is unfinished',
       'end': 'the leaf counts did not close up at the end', 'loop': 'the belt went round without finishing',
       'seed': 'no starting star fits'}
board = []      # (n, short name, ok)

def frame(title, sub, adj, pos, state, n, banner=None, ok=None):
    im = Image.new('RGB', (W * SS, H * SS), 'white'); d = ImageDraw.Draw(im)
    S = lambda x: int(round(x * SS))
    d.text((S(20), S(12)), title, fill=INK, font=F(17, True)); d.text((S(20), S(38)), sub, fill='#555', font=F(12))
    cx, cy, R = 270, 310, 225
    px = {v: (S(cx + R * x), S(cy - R * y)) for v, (x, y) in pos.items()}
    P, lab, new = state if state else ([], [], None)
    here = {v: i for i, v in enumerate(lab)}
    rad = S(7 if n <= 30 else 4.5 if n <= 60 else 3.2)
    for v in adj:
        for w in adj[v]:
            if str(v) < str(w) or type(v) != type(w):
                if (str(v), id(v)) < (str(w), id(w)):
                    on = v in here and w in here; isnew = on and new in (v, w)
                    d.line([px[v], px[w]], fill=RED if isnew else BLUE if on else GREY, width=S(2.6 if isnew else 1.2))
    for v in adj:
        c = GREY if v not in here else RED if v == new else YEL if here[v] == 0 else BLUE
        x, y = px[v]; d.ellipse([x - rad, y - rad, x + rad, y + rad], fill=c)
        if n <= 30 and v in here:
            t = str(here[v]); tw = d.textlength(t, font=F(8, True)); d.text((x - tw / 2, y - S(5)), t, fill='white', font=F(8, True))
    # brackets
    x0, x1, yb = 570, 1050, 500; dx = (x1 - x0) / (n - 1)
    d.line([S(x0), S(yb), S(x0 + dx * max(len(lab) - 1, 0)), S(yb)], fill='#999', width=S(1))
    for a, b in sorted(P, key=lambda e: (new is not None and here.get(new) in e)):
        isnew = new is not None and here[new] in (a, b)
        xa, xb = x0 + dx * a, x0 + dx * b; rr = (xb - xa) / 2
        d.arc([S(xa), S(yb - rr), S(xb), S(yb + rr)], 180, 360, fill=RED if isnew else BLUE, width=S(2.4 if isnew else 1))
    pr = S(3.2 if n <= 30 else 2.2 if n <= 60 else 1.5)
    for i, v in enumerate(lab):
        x = S(x0 + dx * i); c = RED if v == new else YEL if i == 0 else BLUE
        d.ellipse([x - pr, S(yb) - pr, x + pr, S(yb) + pr], fill=c)
        if n <= 30:
            t = str(i); d.text((x - d.textlength(t, font=F(8)) / 2, S(yb + 7)), t, fill='#555', font=F(8))
    m = len(P)
    d.text((S(x0), S(70)), f'placed {m + 1 if lab else 0} of {n}', fill=INK, font=F(20, True))
    if m: d.text((S(x0), S(98)), f'bracket lengths 1..{m}, each used once', fill='#555', font=F(12))
    d.rectangle([S(x0), S(124), S(x1), S(132)], fill='#eceef1')
    d.rectangle([S(x0), S(124), S(x0 + (x1 - x0) * (m + 1 if lab else 0) / n), S(132)], fill=GREEN if ok else RED if ok is False else BLUE)
    if banner:
        col = GREEN if ok else RED
        d.rectangle([S(x0), S(146), S(x1), S(146 + 22 * len(banner) + 10)], fill=col)
        for i, line in enumerate(banner): d.text((S(x0 + 10), S(151 + 22 * i)), line, fill='white', font=F(13 if i else 15, True if i == 0 else False))
    # scoreboard
    x = 20
    for (bn, name, bok) in board:
        t = f"{bn} {name.replace('random leafy ', '').replace(' of unequal size', '').replace('regular', 'reg.')}"; tw = d.textlength(t, font=F(10)) / SS + 30
        d.rectangle([S(x), S(H - 34), S(x + tw), S(H - 12)], fill=GREEN if bok else RED)
        d.text((S(x + 8), S(H - 30)), ('built  ' if bok else 'stuck  ')[:0] + t + (' ✓' if bok else ' ✗'), fill='white', font=F(10))
        x += tw + 6
    return im.resize((OW, OH), Image.LANCZOS)

frames = []; durs = []
def film(n_nom, name, rule, adj, states, ok, why, extra=''):
    n = len(adj); pos = layout(adj)
    for P, lab, _ in states: assert sorted(b - a for a, b in P) == list(range(1, len(P) + 1)) and len(lab) == len(P) + 1
    title = f'{n} vertices  ·  {name}'; sub = f'rule: {rule}{extra}'
    frames.append(frame(title, sub, adj, pos, None, n)); durs.append(900)
    for st in states: frames.append(frame(title, sub, adj, pos, st, n)); durs.append(70)
    last = states[-1] if states else None; placed = len(last[1]) if last else 0
    if ok: ban = ['BUILT', f'all {n} vertices placed, graceful after every single leaf']
    else: ban = [f'STUCK at {placed} of {n}'] + wrap(why, 62)
    board.append((n, name, ok))
    frames.append(frame(title, sub, adj, pos, (last[0], last[1], None) if last else None, n, ban, ok)); durs.append(2600 if not ok else 1700)
    print(f'{n_nom:4d} {name:28s} n={n:3d} {"BUILT" if ok else "STUCK at %d" % placed}  {extra}  {"" if ok else why}')

def wrap(s, k):
    out = []; cur = ''
    for w in s.split():
        if len(cur) + len(w) + 1 > k: out.append(cur); cur = w
        else: cur = (cur + ' ' + w).strip()
    return out + [cur]

R = random.Random(SEED)
for N in SIZES:
    # 1. star skeleton, unequal arms: two-pointer walk
    k = R.randint(4, max(5, N // 6)); cuts = sorted(R.sample(range(1, N - 2 - k), k - 1)); b = [0] + cuts + [N - 2 - k]
    sizes = [b[i + 1] - b[i] for i in range(k)]
    adj, states = two_pointer(sizes)
    film(N, 'arms of unequal size', 'two-pointer walk', adj, states, len(states) + 1 == len(adj), '', f'   arm sizes {sizes}')
    # 2. regular lobster: one belt
    cands = sorted(((abs(S_ * (1 + lS + p * (1 + lP)) - N), S_, p, lS, lP) for S_ in range(2, 13, 2) for p in (1, 2)
                    for lP in range(1, 6) for lS in range(max(1, 2 * p * lP - p), 2 * p * lP - p + 8)))   # leaf counts inside Rule L's stated condition
    for dlt, S_, p, lS, lP in cands[:40]:
        adj = reg_lobster(S_, p, lS, lP); stt, st, tried = best_belt(adj, True)
        if stt == 'ok': break
    film(N, 'regular lobster', 'one conveyor belt, spine-first on one side', adj, realize(st), stt == 'ok', WHY.get(stt, stt), f'   ({tried} starts tried)')
    # 3, 4. random leafy lobster / random leafy tree: one belt, best start
    for fam, nm in (('lobster', 'random leafy lobster'), ('general', 'random leafy tree')):
        adj, tag, w = leafy(fam, N, R, kmax=max(3, N // 5))
        stt, st, tried = best_belt(adj)
        film(N, nm, 'one conveyor belt', adj, realize(st) if st else [], stt == 'ok', WHY.get(stt, stt),
             f'   (best of {tried} starts)' if stt != 'ok' else f'   ({tried} starts tried)')
frames.append(frames[-1]); durs.append(4000)
q = [f.quantize(colors=24, method=Image.MEDIANCUT, dither=Image.NONE) for f in frames]
q[0].save(OUT, save_all=True, append_images=q[1:], duration=durs, loop=0, optimize=False)
print(len(frames), 'frames ->', OUT, os.path.getsize(OUT) // 1024, 'kB')
