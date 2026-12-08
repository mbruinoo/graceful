# dgif.py : the two-leaf move (D) drawn step by step.  Input: a draw_*.out file from ../ (vertex at each label after each move).
# Each move: (1) the placement, (2) two gaps open and old brackets stretch by 0, 1 or 2, leaving two lengths free,
# (3) the two new brackets take the free lengths.  Every placement is re-checked from the definition.
import sys, os, math
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
src = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, '..', 'draw_m12_1_D.out')
out = sys.argv[2] if len(sys.argv) > 2 else os.path.join(HERE, 'two_leaf_m12.gif')
L = open(src).read().split('\n')
E = [tuple(int(x) for x in e.split('-')) for e in L[0].split(':')[1].split()]
seqs = []
for ln in L[1:]:
    if ln.startswith('start'): seqs.append([int(t, 36) for t in ln.split()[1:]])
    elif ln.startswith('D gaps'): seqs.append([int(t, 36) for t in ln.split('new:')[0].split()[3:]])
n = len(E) + 1; adj = {v: [] for v in range(n)}
for a, b in E: adj[a].append(b); adj[b].append(a)
def brackets(seq):
    pos = {v: i for i, v in enumerate(seq)}
    B = [(min(pos[a], pos[b]), max(pos[a], pos[b]), (a, b)) for a, b in E if a in pos and b in pos]
    assert sorted(h - l for l, h, _ in B) == list(range(1, len(seq))), seq
    return B
for s in seqs: brackets(s)
def splittable(old, new):      # is the move two single insertions?  (drop one new leaf, compact, still graceful)
    for v in set(new) - set(old):
        t = [x for x in new if x != v]
        pos = {x: i for i, x in enumerate(t)}
        if sorted(abs(pos[a] - pos[b]) for a, b in E if a in pos and b in pos) == list(range(1, len(t))): return True
    return False
# tree layout (layered from vertex 0's centre)
def layout():
    root = max(adj, key=lambda v: len(adj[v])); par = {root: None}; order = [root]
    for v in order:
        for w in adj[v]:
            if w not in par: par[w] = v; order.append(w)
    ch = {v: [w for w in adj[v] if par[w] == v] for v in adj}; wt = {}
    for v in reversed(order): wt[v] = max(1, sum(wt[w] for w in ch[v]))
    pos = {}
    def place(v, x0, x1, d):
        pos[v] = ((x0 + x1) / 2, d); x = x0
        for w in ch[v]: sp = (x1 - x0) * wt[w] / wt[v]; place(w, x, x + sp, d + 1); x += sp
    place(root, 0, 1, 0); D = max(d for _, d in pos.values())
    return {v: (x, d / D) for v, (x, d) in pos.items()}
tpos = layout()
SS = 2; W, H = 900, 560
F = lambda s, b=False: ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans%s.ttf' % ('-Bold' if b else ''), s * SS)
S = lambda x: int(round(x * SS))
INK, GREY, BLUE, RED, YEL = '#222', '#d4d8de', '#30638e', '#d1495b', '#edae49'
STR = {0: '#8a94a3', 1: '#30638e', 2: '#7b3fa0'}
X0, X1, YB = 60, 660, 470; DX = (X1 - X0) / (n - 1)
def draw(title, sub, xs, B, colour, newv=(), newB=(), hollow=(), boxes=None, seq_now=()):
    im = Image.new('RGB', (W * SS, H * SS), 'white'); d = ImageDraw.Draw(im)
    d.text((S(24), S(14)), title, fill=INK, font=F(18, True)); d.text((S(24), S(42)), sub, fill='#555', font=F(13))
    # tree, top right
    tx = lambda v: (S(690 + 190 * tpos[v][0]), S(110 + 150 * tpos[v][1]))
    d.text((S(690), S(80)), 'the tree being built', fill='#777', font=F(10))
    for a, b in E:
        on = a in seq_now and b in seq_now; nw = (a, b) in newB or (b, a) in newB
        d.line([tx(a), tx(b)], fill=RED if nw else BLUE if on else GREY, width=S(2.4 if nw else 1.3))
    for v in adj:
        x, y = tx(v); r = S(5); d.ellipse([x - r, y - r, x + r, y + r], fill=RED if v in newv else BLUE if v in seq_now else GREY)
    # rail
    d.line([S(X0 - 10), S(YB), S(X1 + 10), S(YB)], fill='#aaa', width=S(1))
    for (lo, hi, e) in B:
        xa, xb = xs[lo], xs[hi]; rr = (xb - xa) / 2; nw = e in newB
        d.arc([S(xa), S(YB - rr), S(xb), S(YB + rr)], 180, 360, fill=RED if nw else colour(e), width=S(3 if nw else 1.8))
    for i, x in enumerate(xs):
        r = S(6)
        if i in hollow: d.ellipse([S(x) - r, S(YB) - r, S(x) + r, S(YB) + r], outline=RED, width=S(2), fill='white')
        else: d.ellipse([S(x) - r, S(YB) - r, S(x) + r, S(YB) + r], fill=RED if i in hollow else BLUE)
        t = str(i); d.text((S(x) - d.textlength(t, font=F(10)) / 2, S(YB + 11)), t, fill='#555', font=F(10))
    if boxes:
        d.text((S(X0), S(H - 44)), 'lengths used:', fill='#555', font=F(11)); bx = X0 + 95
        for k, col in boxes:
            d.rectangle([S(bx), S(H - 48), S(bx + 24), S(H - 26)], fill=col if col else 'white', outline='#999' if col else RED, width=S(1 if col else 2))
            t = str(k); d.text((S(bx + 12) - d.textlength(t, font=F(10)) / 2, S(H - 43)), t, fill='white' if col else RED, font=F(10))
            bx += 28
    return im.resize((W, H), Image.LANCZOS)
frames = []; durs = []
def add(im, ms): frames.append(im); durs.append(ms)
blue = lambda e: BLUE
seq = seqs[0]; xs = [X0 + DX * i for i in range(len(seq))]
add(draw('Start: one edge', 'A placement: vertices on a line, one bracket per edge, lengths 1..m each used once.', xs, brackets(seq), blue,
         boxes=[(1, BLUE)], seq_now=seq), 2200)
for k in range(1, len(seqs)):
    old, new = seqs[k - 1], seqs[k]; m = len(old) - 1
    newv = [v for v in new if v not in old]; npos = [new.index(v) for v in newv]
    Bo = brackets(old); Bn = brackets(new)
    mp = {i: new.index(v) for i, v in enumerate(old)}          # old label -> new label
    stretch = {e: (mp[hi] - mp[lo]) - (hi - lo) for lo, hi, e in Bo}
    word = ''.join(str(stretch[e]) for lo, hi, e in sorted(Bo, key=lambda b: b[1] - b[0]))
    usedlen = {mp[hi] - mp[lo]: STR[stretch[e]] for lo, hi, e in Bo}
    free = [x for x in range(1, m + 3) if x not in usedlen]
    split = splittable(old, new)
    T = f'Move {k} of {len(seqs) - 1}:  {m + 1} vertices  →  {m + 3} vertices'
    xo = [X0 + DX * i for i in range(len(old))]
    add(draw(T, f'Before: graceful, lengths 1..{m}.', xo, Bo, blue, boxes=[(x, BLUE) for x in range(1, m + 1)], seq_now=old), 1100)
    for f in range(1, 9):                                         # gaps open
        t = f / 8; xi = [X0 + DX * (i + (mp[i] - i) * t) for i in range(len(old))]
        add(draw(T, 'Two gaps open.  Each old bracket stretches by the number of new points under it.', xi, Bo, lambda e: STR[stretch[e]], seq_now=old), 70)
    xn = [X0 + DX * i for i in range(len(new))]
    Bold_in_new = [(mp[lo], mp[hi], e) for lo, hi, e in Bo]
    bx = [(x, usedlen.get(x)) for x in range(1, m + 3)]
    add(draw(T, f'Stretch by length: {word}   (grey 0, blue 1, purple 2).  All still different; lengths {free[0]} and {free[1]} are free.',
             xn, Bold_in_new, lambda e: STR[stretch[e]], hollow=npos, boxes=bx, seq_now=old), 2600)
    newB = [e for lo, hi, e in Bn if e[0] in newv or e[1] in newv]
    msg = ('This one splits into two ordinary one-leaf moves.' if split else 'Neither leaf could be added alone: only the pair is graceful.')
    add(draw(T, f'Two new leaves take lengths {free[0]} and {free[1]}.  ' + msg, xn, Bn, blue, newv=newv, newB=newB,
             boxes=[(x, RED if x in free else BLUE) for x in range(1, m + 3)], seq_now=new), 2800)
    print(k, 'gaps->labels', npos, 'word', word, 'free', free, 'splittable', split)
seq = seqs[-1]; xs = [X0 + DX * i for i in range(len(seq))]
add(draw(f'Built: all {n} vertices, graceful after every move', 'One-leaf moves alone cannot build any graceful placement of this tree (exhaustive search).', xs, brackets(seq), blue,
         boxes=[(x, BLUE) for x in range(1, n)], seq_now=seq), 5000)
q = [f.quantize(colors=32, method=Image.MEDIANCUT, dither=Image.NONE) for f in frames]
q[0].save(out, save_all=True, append_images=q[1:], duration=durs, loop=0)
print(len(frames), 'frames', os.path.getsize(out) // 1024, 'kB', sum(durs) / 1000, 's')
frames[12].save('/tmp/claude-0/-home-user-graceful/0371e752-f73a-552a-b40d-e3821e32333f/scratchpad/d12.png')
frames[-2].save('/tmp/claude-0/-home-user-graceful/0371e752-f73a-552a-b40d-e3821e32333f/scratchpad/dlast.png')
