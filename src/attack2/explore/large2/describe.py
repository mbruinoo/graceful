# Describe wfind builds in plain terms.
#   python3 describe.py FILE TAG [draw]   one build: seed, then each run as gap/r/word with fed vertices;
#                                         with 'draw', an ASCII rail at the start of every run and at the end.
#   python3 describe.py FILE --stats      per found build: seed size (end insertions), run lengths,
#                                         distinct vertices fed per run, run gap position (g/m), and
#                                         "sweep" = correlation of insertion time with distance from the start edge.
import sys, collections

def parse(line):
    f = dict(t.split('=', 1) for t in line.split() if '=' in t and not t.startswith('tree'))
    tree = [tuple(map(int, t.split('-'))) for t in line.split(' tree=')[1].split()]
    st = f['start'].split(':', 1)[1]
    P = [tuple(map(int, e.split('-'))) for e in st.split(',')]
    mp = list(map(int, f['map'].split(',')))
    mv = [tuple(map(int, x.split('.'))) for x in f['moves'].split(',')] if f.get('moves') else []
    return tree, P, mp, mv

def replay(P, mp, mv, ndeg):
    """yield events (kind, run, g, r, side, recv_vertex, new_vertex, placement_before, map_before)"""
    m = len(P); cg, cr, run = -1, 0, 0; ev = []
    for g, t, w in mv:
        sh = lambda x: x + 1 if x >= g else x
        r = abs(g - sh(t)); before = (list(P), list(mp))
        if g == 0: kind = 'B'
        elif g == m + 1: kind = 'T'
        else:
            kind = 'a' if t < g else 'b'
            if not (cg == g and cr == r): run += 1
        if kind == 'B' and cg >= 0: cg += 1
        if kind in 'ab': cg, cr = (g if t < g else g + 1), r
        ev.append((kind, run if kind in 'ab' else 0, g, r, mp[t], w, before))
        P = [(sh(a), sh(b)) for a, b in P] + [tuple(sorted((g, sh(t))))]
        mp = mp[:g] + [w] + mp[g:]; m += 1
    return ev, P, mp

def rail(P, mp, ndeg, gap=None, r=None):
    """two text lines: label positions, vertex 'state' (L leaf, o complete inner, * still short of children);
    gap marked by '|' ; receivers marked '^'."""
    m = len(P); deg = collections.Counter()
    for a, b in P: deg[a] += 1; deg[b] += 1
    s1 = ''; s2 = ''
    for x in range(m + 1):
        if gap is not None and x == gap: s1 += '|'; s2 += '|'
        v = mp[x]
        c = 'L' if ndeg[v] == 1 else ('o' if deg[x] == ndeg[v] else '*')
        s1 += c
        s2 += '^' if gap is not None and (x == gap - r or x == gap + r - 1) else ' '
    if gap is not None and gap == m + 1: s1 += '|'
    return s1, s2

def nbr(tree):
    nb = collections.defaultdict(list)
    for a, b in tree: nb[a].append(b); nb[b].append(a)
    return nb

def one(line, draw):
    tree, P, mp, mv = parse(line); nb = nbr(tree); ndeg = {v: len(nb[v]) for v in nb}
    ev, Pf, mpf = replay(P, mp, mv, ndeg)
    tag = line.split()[0]; n = len(tree) + 1
    inner = sum(1 for v in nb if ndeg[v] > 1)
    print(f'== {tag}: n={n}, inner vertices {inner}, leaves {n - inner}, start {P} on T-vertices {mp}')
    seed = [e for e in ev if e[0] in 'BT']
    print(f'seed: {len(seed)} end insertions -> caterpillar on {len(P) + 1 + len(seed)} vertices: ' + ''.join(e[0] for e in seed))
    runs = collections.OrderedDict()
    for e in ev:
        if e[0] in 'ab': runs.setdefault(e[1], []).append(e)
    for k, es in runs.items():
        g, r = es[0][2], es[0][3]; Pb, mb = es[0][6]; m = len(Pb)
        word = ''.join(e[0] for e in es)
        fed = collections.OrderedDict()
        for e in es: fed.setdefault(e[4], []).append(e[5])
        desc = ', '.join(f'{v}({"inner" if ndeg[v] > 1 else "leaf"})x{len(c)}' for v, c in fed.items())
        newinner = sum(1 for e in es if ndeg[e[5]] > 1)
        print(f'run {k}: placement has {m + 1} vertices, gap {g} (at {g / (m + 1):.2f} of the rail), r={r}, '
              f'{len(es)} insertions, word {word}')
        print(f'   fed in order: {desc}; new inner vertices created: {newinner}')
        if draw:
            s1, s2 = rail(Pb, mb, ndeg, g, r); print('   ' + s1); print('   ' + s2)
    if draw:
        s1, _ = rail(Pf, mpf, ndeg); print('final ' + s1)

def stats(fn):
    rows = []
    for line in open(fn):
        if 'status=found' not in line: continue
        tree, P, mp, mv = parse(line); nb = nbr(tree); ndeg = {v: len(nb[v]) for v in nb}
        ev, _, _ = replay(P, mp, mv, ndeg); n = len(tree) + 1
        seed = sum(1 for e in ev if e[0] in 'BT') + len(P) + 1
        runs = collections.OrderedDict()
        for e in ev:
            if e[0] in 'ab': runs.setdefault(e[1], []).append(e)
        lens = [len(es) for es in runs.values()]
        fedv = [len(set(e[4] for e in es)) for es in runs.values()]
        pos = [es[0][2] / (len(es[0][6][0]) + 1) for es in runs.values()]
        # sweep: insertion time vs BFS distance from the start vertices
        dist = {v: 0 for v in mp}; q = list(mp)
        for v in q:
            for w in nb[v]:
                if w not in dist: dist[w] = dist[v] + 1; q.append(w)
        xs = list(range(len(ev))); ys = [dist[e[5]] for e in ev]
        if len(xs) > 2:
            mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
            sxy = sum((a - mx) * (b - my) for a, b in zip(xs, ys)); sxx = sum((a - mx) ** 2 for a in xs); syy = sum((b - my) ** 2 for b in ys)
            cor = sxy / (sxx * syy) ** .5 if syy > 0 else 0
        else: cor = 0
        rows.append((line.split()[0], n, seed, lens, fedv, [round(p, 2) for p in pos], round(cor, 2)))
        print(f'{line.split()[0]} n={n} seed={seed} runlens={lens} fedvertices={fedv} gappos={[round(p, 2) for p in pos]} sweep={cor:.2f}')
    return rows

if __name__ == '__main__':
    fn = sys.argv[1]
    if sys.argv[2] == '--stats': stats(fn)
    else:
        for line in open(fn):
            if line.split()[0] == sys.argv[2]: one(line, len(sys.argv) > 3)
