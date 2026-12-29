"""Written from the definitions in THREE_STEPS.md; shares no code with the C++ programs.
python3 -I check.py rows FILE...            test every row from the definition
python3 -I check.py small MAXNODES LETTERS FILE... every tree to MAXNODES: spelled by the rows, or searched completely
python3 -I check.py build N MAXNODES LETTERS FILE... build N random trees over LETTERS (plus periodic ones) from the rows, test each
A row:  B p w q numbers  |  T w q r numbers."""
import sys, random
# letter: list of children of the branch root, each with that many leaves; None = no branch
KIDS = {"e": None, "a": [], "b": [0], "c": [0, 0], "d": [1], "f": [2], "g": [0, 1], "h": [0, 2], "i": [1, 1], "j": [1, 2], "k": [2, 2]}
SHAPE = {}
def shape(ch):                          # one letter: (number of nodes, edges inside it); node 0 is the spine node
    if ch not in SHAPE:
        n, E = 1, []
        if KIDS[ch] is not None:
            E.append((0, 1)); n = 2
            for leaves in KIDS[ch]:
                c = n; E.append((1, c)); n += 1
                for _ in range(leaves):
                    E.append((c, n)); n += 1
        SHAPE[ch] = (n, E)
    return SHAPE[ch]
def tree(word):                         # a stretch: spine nodes in a path
    n, E, spine = 0, [], []
    for ch in word:
        k, e = shape(ch)
        E += [(a + n, b + n) for a, b in e]
        if spine: E.append((spine[-1], n))
        spine.append(n); n += k
    col = [None] * n; col[0] = 0; adj = [[] for _ in range(n)]
    for a, b in E: adj[a].append(b); adj[b].append(a)
    st = [0]
    while st:
        x = st.pop()
        for y in adj[x]:
            if col[y] is None: col[y] = 1 - col[x]; st.append(y)
    return n, E, spine, col
def sum_labelling(n, E, col, f):
    if len(f) != n or len(E) != n - 1 or None in col: return False
    for c in (0, 1):
        own = sorted(f[v] for v in range(n) if col[v] == c)
        if own != list(range(len(own))): return False
    return sorted(f[a] + f[b] for a, b in E) == list(range(n - 1))
def parse(line):
    t = line.split()
    if t[0] == "B": return "B", t[2], int(t[1]), int(t[3]), list(map(int, t[4:]))
    return "T", t[1], int(t[3]), int(t[2]), list(map(int, t[4:]))       # p = the cap's own number
def place(col, f, v): return col.count(col[v]) - 1 - f[v]
CACHE = {}
def test(kind, w, p, q, f):
    full = w if kind == "B" else "e" + w
    if full not in CACHE:
        if len(CACHE) > 200000: CACHE.clear()
        CACHE[full] = tree(full)
    n, E, spine, col = CACHE[full]
    first = spine[0] if kind == "B" else 0
    return sum_labelling(n, E, col, f) and f[first] == p and place(col, f, spine[-1]) == q
def turn(kind, w, p, q, f):
    """the same labelled stretch read from the other end, every number replaced by (size of its colour) - 1 - itself"""
    full = w if kind == "B" else "e" + w
    n, E, spine, col = tree(full); size = [col.count(0), col.count(1)]
    blocks = [list(range(s, s + shape(ch)[0])) for s, ch in zip(spine, full)]
    g = [size[col[v]] - 1 - f[v] for b in reversed(blocks) for v in b]
    return "B", full[::-1], q, p, g
def read(files, keep_all):
    for name in files:
        for line in open(name):
            yield parse(line)
def search(word):
    """complete search for a sum labelling of cap + word: nodes in breadth-first order, edge sums all different"""
    n, E, spine, col = tree("e" + word); adj = [[] for _ in range(n)]
    for a, b in E: adj[a].append(b); adj[b].append(a)
    root = max(range(n), key=lambda v: len(adj[v])); order = [root]; par = {root: None}
    for v in order:
        for u in adj[v]:
            if u not in par: par[u] = v; order.append(u)
    f = [None] * n; size = [col.count(0), col.count(1)]; used = [set(), set()]; sums = set()
    def go(i):
        if i == n: return True
        v = order[i]; c = col[v]
        for x in range(size[c]):
            if x in used[c]: continue
            s = None if par[v] is None else x + f[par[v]]
            if s in sums: continue
            f[v] = x; used[c].add(x)
            if s is not None: sums.add(s)
            if go(i + 1): return True
            used[c].discard(x); sums.discard(s); f[v] = None
        return False
    if not go(0): return False
    assert sum_labelling(n, E, col, f); return True
def canon(word):
    n, E, spine, col = tree("e" + word); adj = [[] for _ in range(n)]
    for a, b in E: adj[a].append(b); adj[b].append(a)
    def enc(v, p): return "(" + "".join(sorted(enc(u, v) for u in adj[v] if u != p)) + ")"
    return n, min(enc(v, None) for v in range(n))
def small(N, letters, chain, parity, nodes):
    words = 0; missed = []
    def go(v):
        nonlocal words
        w = v + "e"; words += 1
        if chain(w) is None: missed.append(w)
        for c in letters:
            if nodes(v + c + "e") <= N: go(v + c)
    go("")
    trees = {}
    for w in missed: trees.setdefault(canon(w), []).append(w)
    none = []; found = 0
    for (n, _), ws in sorted(trees.items()):
        if search(ws[0]): found += 1
        else: none.append((n, ws, any(parity(w) for w in ws)))
    print("words", words, "not spelled by rows", len(missed), "; their trees", len(trees), "labelled by search", found, "; without a labelling", len(none))
    for x in none: print(x[0], "parity" if x[2] else "other", " ".join(x[1]))
def main():
    mode = sys.argv[1]
    if mode == "rows":
        n = bad = 0
        for row in read(sys.argv[2:], True):
            n += 1
            if not test(*row): bad += 1; print("BAD", row[:4])
        print("rows", n, "wrong", bad); return
    N = int(sys.argv[2]); rnd = random.Random(1); Q0 = 16
    MAX = N if mode == "small" else int(sys.argv[3])
    start, mid = {}, {}                 # start[word] = [(q, row)], mid[(p, word)] = [(q, row)]; a row is (line, turned?)
    longest = 1
    for name in sys.argv[4 if mode == "small" else 5:]:
        for line in open(name):
            t = line.split()
            if t[0] == "B":
                p, w, q = int(t[1]), t[2], int(t[3]); offers = [(p, w, q, False), (q, w[::-1], p, True)]
            else:
                w, q, r = t[1], int(t[2]), int(t[3]); start.setdefault(w, {}).setdefault(q, (line, False)); offers = [(q, w[::-1] + "e", r, True)]
            for p, w, q, turned in offers:
                longest = max(longest, len(w))
                if p < Q0: mid.setdefault((p, w), {}).setdefault(q, (line, turned))
    def labelled(src):
        row = parse(src[0])
        return turn(*row) if src[1] else row
    def chain(word):                    # pieces that spell word: the first holds the cap
        L = len(word); back = [dict() for _ in range(L + 1)]
        for j in range(1, min(L, longest) + 1):
            for q, src in start.get(word[:j], {}).items():
                if q < Q0 or j == L: back[j].setdefault(q, (0, None, src))
        back[0][0] = None               # the cap alone: one node on place 0
        for i in range(L):
            for p in list(back[i]):
                for j in range(i + 1, min(L, i + longest) + 1):
                    for q, src in mid.get((p, word[i:j]), {}).items():
                        if q < Q0 or j == L: back[j].setdefault(q, (i, p, src))
        if not back[L]: return None
        i, q, out = L, next(iter(back[L])), []
        while i > 0:
            a, p, src = back[i][q]; out.append(src)
            if p is None: return "start", out[::-1]
            i, q = a, p
        return "cap", out[::-1]
    def assemble(word, how, pieces):
        n, E, col, f, last = 1, [], [0], [0], 0          # the cap alone
        for idx, src in enumerate(pieces):
            kind, w, p, q, g = labelled(src)
            if idx == 0 and how == "start":
                assert kind == "T"
                n, E, spine, col = tree("e" + w); f = g; last = spine[-1]; continue
            assert kind == "B"
            m, F, spine, c2 = tree(w)
            x = last; Ec = col[x]; Fc = 1 - Ec; size = [col.count(0), col.count(1)]
            assert size[Ec] - 1 - f[x] == p                # the block's entry is the place where we stand
            col += [Fc if c2[v] == c2[0] else Ec for v in range(m)]
            f += [g[v] + (size[Fc] if c2[v] == c2[0] else size[Ec]) for v in range(m)]
            E += [(a + n, b + n) for a, b in F] + [(x, n + spine[0])]
            last = n + spine[-1]; n += m
        return n, E, col, f
    def nodes(w): return 1 + sum(shape(c)[0] for c in w)
    def parity(w):
        v = w[:-1]
        return len(v) % 4 == 3 and all(c == "eb"[i % 2] for i, c in enumerate(v))
    letters = sys.argv[3 if mode == "small" else 4]
    if mode == "small": return small(N, letters, chain, parity, nodes)
    done = bad = missed = big = 0
    for t in range(N):
        target = rnd.randint(23, MAX) if t % 4 == 0 else rnd.randint(23, 150)
        if t % 5 == 4:
            per = "".join(rnd.choice(letters) for _ in range(rnd.randint(1, 4))); v = per
            while nodes(v) + 1 < target: v += per
        else:
            wt = [rnd.random() ** 3 + .001 for _ in letters]; v = ""
            while nodes(v) + 1 < target: v += rnd.choices(letters, wt)[0]
        w = v + "e"
        if parity(w) or nodes(w) < 23: continue
        c = chain(w)
        if c is None: missed += 1; print("NOT SPELLED", w); continue
        n, E, col, f = assemble(w, *c)
        m, E2, spine, col2 = tree("e" + w)
        same = n == m and sorted(map(sorted, E)) == sorted(map(sorted, E2))
        if same and sum_labelling(n, E, col, f): done += 1; big = max(big, n)
        else: bad += 1
    print("built and tested", done, "wrong", bad, "not spelled", missed, "largest", big, "nodes")
main()
