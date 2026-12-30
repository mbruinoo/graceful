# Whole trees: a lopsided junction N under a balanced junction J = (N, G).  Rough labelling from ref15.py, then cuts and
# end places written here from page eight section 3; pieces labelled by reader B's labeller (oracle.cpp, only proposes);
# the finished tree is tested from the definition.   ORACLE=path python3 whole.py <case> [control]
import os, subprocess, sys, random
from ref15 import *

def word(n, rng, e=1):
    """letters with exactly n nodes; page eight condition 5 with e = 1 (colour difference of initial parts, no 000,
    no 15 letters all 1/3 or alternating 0/2)"""
    OD = (1, 0, 1, 2); w, d, total = [], 0, 0
    while total < n:
        cand = []
        for c in range(4):
            nd = d + (1 if len(w) % 2 == 0 else -1)*OD[c]; t = w[-14:] + [c]
            if total + c + 1 > n or abs(nd) > e or t[-3:] == [0, 0, 0]: continue
            if len(t) == 15 and (set(t) <= {1, 3} or (set(t) == {0, 2} and all(x != y for x, y in zip(t, t[1:])))): continue
            cand.append((c, nd))
        if not cand:
            for _ in range(min(3, len(w))):
                c = w.pop(); d -= (1 if len(w) % 2 == 0 else -1)*OD[c]; total -= c + 1
            continue
        c, d = rng.choice(cand); w.append(c); total += c + 1
    return w

def piece_tree(w):
    n = 0; edges, spine = [], []
    for c in w:
        v = n; n += 1
        if spine: edges.append((spine[-1], v))
        spine.append(v)
        if c:
            m = n; n += 1; edges.append((v, m))
            for _ in range(c - 1): edges.append((m, n)); n += 1
    return n, edges, spine[0], spine[-1]

ORC = None
def oracle(w, p, q):
    global ORC
    if ORC is None: ORC = subprocess.Popen([os.environ['ORACLE']], stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True)
    ORC.stdin.write(f"{''.join(map(str, w))} {p} {q}\n"); ORC.stdin.flush()
    r = ORC.stdout.readline().split()
    return None if not r or r[0] == 'FAIL' else [int(x) for x in r]

def realise(Z, lengths, rng, control=None):
    """lengths: stretch id -> node count. Z.blk[b] = (rough length, kind, sid, part)"""
    words = {s: word(n, rng) for s, n in lengths.items()}
    cut = {}
    byst = {}
    for b in Z.order:
        ln, kind, sid, part = Z.blk[b]
        if kind == 'piece': byst.setdefault(sid, {})[part] = (b, ln)
    pword = {}
    for sid, parts in byst.items():
        w = words[sid]; pref = [0]
        for c in w: pref.append(pref[-1] + c + 1)
        cuts = [0]; acc = 0
        for k in range(len(parts) - 1):
            acc += parts[k][1]
            cuts.append(min(range(len(pref)), key=lambda i: abs(pref[i] - acc)))
        cuts.append(len(w))
        for k in range(len(parts)):
            pword[parts[k][0]] = w[cuts[k]:cuts[k+1]]
    N = 0; te = []; nodes = {}; ends = {}; npiece = {}
    for b in Z.order:
        if Z.blk[b][1] == 'junction': nodes[b] = range(N, N+1); ends[b, 'j'] = N; N += 1; continue
        n, es, f, l = piece_tree(pword[b]); te += [(N+x, N+y) for x, y in es]
        nodes[b] = range(N, N+n); ends[b, 'first'] = N+f; ends[b, 'last'] = N+l; npiece[b] = n; N += n
    te += [(ends[a[0], a[1]], ends[c[0], c[1]]) for a, c, _ in Z.edges]
    assert len(te) == N-1
    head = [-1]*N; nxt = [0]*(2*len(te)); to = [0]*(2*len(te))
    for k, (x, y) in enumerate(te):
        for s, (a, b) in enumerate(((x, y), (y, x))):
            i = 2*k+s; to[i] = b; nxt[i] = head[a]; head[a] = i
    col = bytearray([2])*N; col[0] = 0; st = [0]; seen = 1
    while st:
        v = st.pop(); i = head[v]
        while i >= 0:
            y = to[i]
            if col[y] == 2: col[y] = 1 - col[v]; st.append(y); seen += 1
            i = nxt[i]
    assert seen == N
    below = {}; cnt = {}; c = [0, 0]
    for b in Z.order:
        below[b] = tuple(c); k1 = sum(col[nodes[b].start:nodes[b].stop]); cnt[b] = (len(nodes[b]) - k1, k1)
        c[0] += cnt[b][0]; c[1] += cnt[b][1]
    idx = {b: i for i, b in enumerate(Z.order)}
    have = lambda b, e: cnt[b][col[ends[b, e]]]
    place = {}
    mode = {}
    for a, c_, above in Z.edges:
        M = sum(below[above]) + len(nodes[above])
        for e in (a, c_):
            if e[1] != 'j': mode[e[0], e[1]] = e[2]
        if a[2] != 'free' and c_[2] != 'free':
            j, z = (a, c_) if Z.blk[a[0]][1] == 'junction' else (c_, a)
            place[j[0], 'j'] = 0
            place[z[0], z[1]] = 0 if idx[j[0]] < idx[z[0]] else have(z[0], z[1]) - 1
        else:
            y, x = (a, c_) if a[2] == 'free' else (c_, a)
            if Z.blk[x[0]][1] == 'junction': px = 0
            else: px = 1 if x[2] == 'bot' else have(x[0], x[1]) - 2
            place[x[0], x[1]] = px
            fx = below[x[0]][col[ends[x[0], x[1]]]] + px
            by = below[y[0]][col[ends[y[0], y[1]]]]
            if control == 'nocolour': fx = sum(below[x[0]])//2 + px; by = sum(below[y[0]])//2
            place[y[0], y[1]] = M - 1 - fx - by
    if control == 'offbyone':
        for a, c_, _ in Z.edges:
            y = a if a[2] == 'free' else c_ if c_[2] == 'free' else None
            if y: place[y[0], y[1]] += 1; break
    # the root of the whole tree is on no edge: pinned at the top
    R = Z.root
    if R: mode[R] = 'top'
    lab = [0]*N
    minq = 10**18; minc = 10**18
    for b in Z.order:
        if Z.blk[b][1] == 'junction':
            v = nodes[b].start; lab[v] = below[b][col[v]] + 0; continue
        for e, o in (('first', 'last'), ('last', 'first')):
            if (b, e) not in place:
                om = mode.get((b, o)); assert om, ('both unused', b)
                place[b, e] = have(b, e) - 2 if om == 'bot' else 1
            elif R == (b, e) and (b, e) not in mode: pass
        if R and R[0] == b and R[1] not in ('j',) and not any((b, R[1]) == (x[0], x[1]) for a, c_, _ in Z.edges for x in (a, c_)):
            place[R] = have(*R) - 2
        p, q = place[b, 'first'], place[b, 'last']
        for e, val in (('first', p), ('last', q)):
            if mode.get((b, e)) == 'free':
                minq = min(minq, val); minc = min(minc, have(b, e) - 1 - val)
        if not (0 <= p < have(b, 'first') and 0 <= q < have(b, 'last')): return N, False, 'place out of range', None
        if os.environ.get('TRACE'): print('  piece', len(nodes[b]), p, q, flush=True)
        loc = oracle(pword[b], p, q)
        if loc is None: return N, False, f'no piece labelling ({len(nodes[b])} nodes, {p}, {q})', None
        for v, l in zip(nodes[b], loc): lab[v] = below[b][col[v]] + l
    n0 = col.count(0)
    for c in (0, 1):
        seenp = bytearray(N)
        for v in range(N):
            if col[v] == c:
                if not 0 <= lab[v] < (n0 if c == 0 else N-n0) or seenp[lab[v]]: return N, False, 'places', None
                seenp[lab[v]] = 1
    s = bytearray(N)
    for x, y in te:
        t = lab[x] + lab[y]
        if not 0 <= t <= N-2 or s[t]: return N, False, 'edge sums', None
        s[t] = 1
    return N, True, '', (minq, minc)

# sizes: w_J (J's parent stretch), v = 8 w, w = 8 w_J as condition 2 asks; end stretches far below condition 1
WJ = 25; w = 8*WJ; v = 8*w; S = 8*v; Y = 74_000; D = 37_000; X = Y + D; G = 110_000; MU = 15
LEN = dict(X=X, Y=Y, S=S, v=v, w=w)

def case(kind):
    N = Lop(X, Y, S, v, w, MU + WJ, MU)
    z = {'inside': N.B//2 + 12345, 'Bfirst': N.B - S//2, 'Sfirst': N.B + S//2 + 777}[kind.split('-')[0]]
    Zn = N.build(z, kind.split('-')[0]); assert Zn, 'row does not apply'
    check(Zn, MU + WJ, MU, z)
    g = name('G'); order = kind.split('-')[1]
    if order == 'P':      # N first, root on top; G (end stretch) second, its root free
        Gz = end_stretch('G', G, G, 0, 0)
        for above in (True, False):
            Z = join(Zn, Gz, WJ, above, wsid='J')
            try: check(Z, MU, MU); return Z, z, above
            except Fail: pass
    else:                 # G first (two pieces), N second: its root is freed inside its parent stretch
        x = z - w//2
        for above in (True, False):
            tg = G + WJ - x if above else N.total - x
            make2, make3, _ = end_stretch('G', G, tg, 0, 0)
            if not 0 < tg < G: continue
            Z = join(make2(), Zn, WJ, above, wsid='J')
            try: check(Z, MU, MU); return Z, z, above
            except Fail as e: print('   order', above, e)
    raise Fail('no order of J works')

if __name__ == '__main__':
    kind = sys.argv[1]; control = sys.argv[2] if len(sys.argv) > 2 else None
    Z, z, above = case(kind)
    lengths = dict(LEN, G=G, J=WJ)
    n, ok, why, mins = realise(Z, lengths, random.Random(5), control)
    print(f"{kind} control={control}: N root at {z}, G {'above' if above else 'below'}, {len(Z.order)} blocks, tree {n} nodes: " +
          (f'exact alpha-labelling; smallest free place/depth {mins}' if ok else 'WRONG: ' + why))
