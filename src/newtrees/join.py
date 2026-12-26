"""Trees made by joining caterpillars and gracefully labelled trees by single edges, built by the rule of
notes/new_trees_from_placement_26dec.md and tested from the definition of a graceful labelling.

  g++ -O2 -o place place.cpp && python3 join.py [trials] [seed]

The placements themselves come from place.cpp (a search); the joining is the rule. A placement that the search
does not find in its time limit is counted as 'not found', never as a success."""
import random, subprocess, sys, os
HERE = os.path.dirname(os.path.abspath(__file__))
PLACE = os.environ.get("PLACE", os.path.join(HERE, "place"))

def caterpillar(w):
    """word: 1 = spine node with a leaf, 0 = bare. Returns n, edges, list of spine nodes."""
    e, n, sp = [], 0, []
    for c in w:
        s = n; n += 1
        if sp: e.append((sp[-1], s))
        if c == "1": e.append((s, n)); n += 1
        sp.append(s)
    return n, e, sp

def in_U2(w):
    """no three bare in a row; in every stretch of the inner steps one side at most 2 ahead (for one naming)"""
    if "000" in w: return False
    def ok(sg):
        best = cur = 0
        for i in range(1, len(w)-1):
            if w[i] == "0": cur = max(0, cur + (sg if i % 2 else -sg))
            best = max(best, cur)
        return best <= 2
    return ok(1) or ok(-1)

def sides(n, e):
    g = [[] for _ in range(n)]
    for a, b in e: g[a].append(b); g[b].append(a)
    c = [None]*n; c[0] = 0; q = [0]
    for x in q:
        for y in g[x]:
            if c[y] is None: c[y] = 1-c[x]; q.append(y)
    assert len(q) == n == len(e)+1
    return c, g

def graceful(n, e, f):
    return sorted(f) == list(range(n)) and sorted(abs(f[a]-f[b]) for a, b in e) == list(range(1, n))

def ask(mode, n, e, fixed):
    s = f"{mode} {n} {len(fixed)} " + " ".join(f"{v} {l}" for v, l in fixed) + " " + " ".join(f"{a} {b}" for a, b in e)
    o = subprocess.run([PLACE], input=s+"\n", capture_output=True, text=True).stdout.split()
    if o == ["none"]: return None
    f = [int(t) for t in o]
    assert graceful(n, e, f) and all(l < 0 or f[v] == l for v, l in fixed)
    return f

def tuck(A, x, fA, B, y, fB):
    """A = (n, edges) alpha-labelled with the side of x low; B labelled so that fB[y] = |B| - 1 - depth of x. The edge xy is added."""
    (a, eA), (b, eB) = A, B
    c, _ = sides(a, eA); s = sum(t == c[x] for t in c)
    depth = s-1-fA[x]; assert fB[y] == b-1-depth
    f = [l if l < s else l+b for l in fA] + [s+l for l in fB]
    return (a+b, eA + [(p+a, q+a) for p, q in eB] + [(x, y+a)]), f

def join_any(A, x, B, y, fB):
    """Theorem 1: try both readings of B. Returns tree, labelling or None, reason."""
    a, eA = A; b = B[0]; c, g = sides(a, eA); s = sum(t == c[x] for t in c)
    two = [v for v in range(a) if len(g[v]) == 2]
    for f in (fB, [b-1-l for l in fB]):
        d = b-1-f[y]
        if d > s-1 or (two == [x] and d % 2): continue
        fA = ask(1, a, eA, [(x, s-1-d)])
        if fA is None: return None, "not found"
        return tuck(A, x, fA, B, y, f), "ok"
    return None, "outside"

def rnd_word(nmin, nmax, test=in_U2):
    while True:
        w = "".join(random.choice("0111" if random.random() < .5 else "01") for _ in range(random.randint(nmin//2, nmax)))
        if nmin <= len(w)+w.count("1") <= nmax and test(w): return w

def rnd_tree(n):
    k = random.choice([1, 3, n])
    return n, [(random.randrange(max(0, i-k), i), i) for i in range(1, n)]

def lobster(w):
    """0 = bare, 1 = with a leaf, 2 = with a leg of 2 nodes"""
    e, n, sp = [], 0, []
    for c in w:
        s = n; n += 1
        if sp: e.append((sp[-1], s))
        for k in range(int(c)): e.append((s if k == 0 else n-1, n)); n += 1
        sp.append(s)
    return n, e, sp

def alpha(n, e, f):
    c, _ = sides(n, e); a = [f[v] for v in range(n) if c[v] == 0]; b = [f[v] for v in range(n) if c[v]]
    return graceful(n, e, f) and (max(a) < min(b) or max(b) < min(a))

def rows_and_lobsters(N):
    from collections import Counter
    # Theorem 2, simplest case: equal colours, sizes never decreasing, any edges; the result must be an alpha-labelling
    C = Counter(); hi = 0
    for _ in range(N):
        def eq(w): n, e, _s = caterpillar(w); return in_U2(w) and 2*sum(sides(n, e)[0]) == n
        ws = sorted((rnd_word(16, 30, eq) for _ in range(random.randint(2, 6))), key=lambda w: len(w)+w.count("1"))
        a, eA, _s = caterpillar(ws[0]); f = ask(1, a, eA, [(0, 0)]); T = last = (a, eA); state = "ok"
        if f is None: C["not found"] += 1; continue
        for w in ws[1:]:
            a, eA, _s = caterpillar(w); x = random.randrange(a); y = random.randrange(last[0])
            c, _ = sides(*T)                               # read T so that y is a high node
            if max(f[v] for v in range(T[0]) if c[v] == c[y]) < T[0]-1: f = [T[0]-1-l for l in f]
            d = T[0]-1-f[y]; s = a//2; assert d <= s-1
            fA = ask(1, a, eA, [(x, s-1-d)])
            if fA is None: state = "not found"; break
            T, f = tuck((a, eA), x, fA, T, y, f); last = (a, eA)
        C[state] += 1
        if state == "ok": assert alpha(*T, f); hi = max(hi, T[0])
    print("rows with equal colours, alpha:", dict(C), f"up to {hi} nodes")
    # Theorem 4: a lobster joined by its last spine node
    C = Counter(); lo, hi = 10**9, 0
    while sum(C.values()) < N:
        w = "".join(random.choice("012") for _ in range(random.randint(9, 20))); m = w[3:-3]
        if "000" in w or not 25 <= sum(map(int, w))+len(w) <= 40 or set(m) == {"1"} or all({p, q} == {"0", "2"} for p, q in zip(m, m[1:])): continue
        a, eA, sp = lobster(w); c, _ = sides(a, eA); x = sp[-1]; s = c.count(c[x])
        b = random.randint(1, min(2*s, 20)); B = rnd_tree(b); y = random.randrange(b); fB = ask(0, *B, [(y, -1)]) if b > 1 else [0]
        if fB is None: C["B not labelled"] += 1; continue
        if b-1-fB[y] > s-1: fB = [b-1-l for l in fB]
        d = b-1-fB[y]; fA = ask(1, a, eA, [(x, s-1-d)])
        if fA is None: C["not found"] += 1; continue
        (n, e), f = tuck((a, eA), x, fA, B, y, fB); assert graceful(n, e, f); C["ok"] += 1; lo, hi = min(lo, n), max(hi, n)
    print("Theorem 4:", dict(C), f"{lo} to {hi} nodes")

def main():
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 300
    random.seed(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
    from collections import Counter
    # Theorem 1: every number of nodes of B up to 2s, s = side of x
    C = Counter(); lo, hi = 10**9, 0
    for _ in range(N):
        w = rnd_word(16, 34); a, eA, _sp = caterpillar(w); x = random.randrange(a)
        c, g = sides(a, eA); s = c.count(c[x])
        if [v for v in range(a) if len(g[v]) == 2] == [x]: C["exceptional node, skipped"] += 1; continue
        b = random.randint(1, min(2*s, 22)); B = rnd_tree(b); y = random.randrange(b)
        fB = ask(0, *B, [(y, -1)]) if b > 1 else [0]
        if fB is None: C["B not labelled"] += 1; continue
        r, why = join_any((a, eA), x, B, y, fB)
        if r: (n, e), f = r; assert graceful(n, e, f); lo, hi = min(lo, n), max(hi, n)
        C[why] += 1
    print("Theorem 1:", dict(C), f"{lo} to {hi} nodes")
    # Theorem 2: rows of caterpillars; each new one hangs by any node on any node of the one before
    C = Counter(); lo, hi = 10**9, 0
    for _ in range(N):
        b = random.randint(2, 14); T = rnd_tree(b); f = ask(0, *T, [(0, -1)]); off = 0; last = T; k = random.randint(2, 6); state = "ok"
        if f is None: C["B not labelled"] += 1; continue
        smax = None
        for i in range(k):
            y = random.randrange(last[0]); need = (b+1)//2 if i == 0 else sides(*last)[0].count(sides(*last)[0][y])
            while True:
                a, eA, _sp = caterpillar(rnd_word(16, 40)); x = random.randrange(a); c, g = sides(a, eA)
                if c.count(c[x]) >= need and [v for v in range(a) if len(g[v]) == 2] != [x]: break
            r, why = join_any((a, eA), x, T, (y if i == 0 else y), f)   # tuck puts the newest piece first, so its nodes keep 0..a-1
            if not r: state = why; break
            (n, e), f = r; T = (n, e); last = (a, eA)
        C[state] += 1
        if state == "ok": assert graceful(*T, f); lo, hi = min(lo, T[0]), max(hi, T[0])
    print("Theorem 2:", dict(C), f"{lo} to {hi} nodes")
    # Theorem 3: O - A - B, the spine ends of A joined to any node of O and any node of B
    C = Counter(); lo, hi = 10**9, 0
    for _ in range(N):
        w = rnd_word(27, 44, lambda w: "000" not in w and "0" in w[2:-2]); a, eA, sp = caterpillar(w); c, g = sides(a, eA)
        G = c.count(c[sp[-1]]); mu = 26*a//100-3; tmax = G-1-mu
        b = random.randint(1, 2*tmax+2); B = rnd_tree(b); y = random.randrange(b); fB = ask(0, *B, [(y, -1)]) if b > 1 else [0]
        if fB is None: C["B not labelled"] += 1; continue
        if b-1-fB[y] > tmax: fB = [b-1-l for l in fB]
        t = b-1-fB[y]; assert t <= tmax
        same = c[sp[0]] == c[sp[-1]]                      # side of the last spine node is the low side
        fA = ask(1, a, eA, [(sp[-1], G-1-t), (sp[0], 0 if same else a-1)])
        if fA is None: C["not found"] += 1; continue
        AB, f = tuck((a, eA), sp[-1], fA, B, y, fB)
        o, eO, _s = caterpillar(rnd_word(16, 24)); z = random.randrange(o); cO, _g = sides(o, eO); s = cO.count(cO[z])
        fO = ask(1, o, eO, [(z, s-1)])                    # depth 0
        if fO is None: C["O not found"] += 1; continue
        if f[sp[0]] == 0: f = [AB[0]-1-l for l in f]
        (n, e), f = tuck((o, eO), z, fO, AB, sp[0], f); assert graceful(n, e, f)
        C["ok"] += 1; lo, hi = min(lo, n), max(hi, n)
    print("Theorem 3:", dict(C), f"{lo} to {hi} nodes")
    rows_and_lobsters(N)
if __name__ == "__main__": main()
