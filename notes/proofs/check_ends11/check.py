# Reader B's checker: builds the tree from the word on its own and tests a labelling from the definition.
# usage: python3 check.py FILE            (lines "word p q place...")
import sys, random
# branch hanging at a spine node, as nested lists of children, depth first
B = {'d': [[[[]]]],                    # a leg of 3 nodes
     'g': [[[], [[]]]],                # a node with arms of 1 and 2 nodes
     'i': [[[[]], [[]]]],              # arms of 2 and 2
     'j': [[[[]], [[], []]]]}          # an arm of 2, and a node with two leaves
def tree(w):
    par = []; sp = []
    def add(p): par.append(p); return len(par) - 1
    def hang(p, kids):
        for k in kids: hang(add(p), k)
    prev = None
    for ch in w:
        s = add(prev); sp.append(s); prev = s
        hang(s, B[ch])
    col = []
    for p in par: col.append(0 if p is None else 1 - col[p])
    return par, col, sp
def ok(w, p, q, f):
    par, col, sp = tree(w); n = len(par)
    if len(f) != n or n < 22: return False
    for c in (0, 1):
        x = sorted(f[v] for v in range(n) if col[v] == c)
        if x != list(range(len(x))): return False
    sides = [col.count(0), col.count(1)]
    # alpha-labelling in graceful numbers: place on side 0, n-1-place on side 1
    g = [f[v] if col[v] == 0 else n - 1 - f[v] for v in range(n)]
    if sorted(g) != list(range(n)): return False
    if sorted(abs(g[v] - g[par[v]]) for v in range(1, n)) != list(range(1, n)): return False
    return f[sp[0]] == p and f[sp[-1]] == q
if __name__ == "__main__":
    rows = [l.split() for l in open(sys.argv[1])]
    good = bad = 0; big = 0; ctl = [0, 0, 0, 0]; tried = [0, 0, 0, 0]; R = random.Random(1)
    for r in rows:
        w, p, q, f = r[0], int(r[1]), int(r[2]), list(map(int, r[3:]))
        if ok(w, p, q, f): good += 1; big = max(big, len(f))
        else: bad += 1; print("BAD", w, p, q)
        # controls: each must be refused
        par = tree(w)[0]; leaf = lambda v: v not in par
        while True:
            a, b = R.sample(range(len(f)), 2)
            if not (leaf(a) and leaf(b) and par[a] == par[b]): break   # twin leaves may be exchanged
        g = f[:]; g[a], g[b] = g[b], g[a]
        if f[a] != f[b]: tried[0] += 1; ctl[0] += ok(w, p, q, g)     # two places exchanged
        tried[1] += 1; ctl[1] += ok(w, p, q + 1, f)                  # wrong far end
        tried[2] += 1; ctl[2] += ok(w, p + 1, q, f)                  # wrong near end
        i = R.randrange(len(w)); w2 = w[:i] + R.choice([c for c in 'dgij' if c != w[i]]) + w[i+1:]
        tried[3] += 1; ctl[3] += ok(w2, p, q, f)                     # another tree
    print(f"{good} right, {bad} wrong, largest {big} nodes; controls wrongly accepted {ctl} of {tried}")
