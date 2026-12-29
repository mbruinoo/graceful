"""python3 -I words.py [N] [P]: the class against the words (up to N nodes), and the parity lemma on every word up to P nodes."""
import sys
LET = "edabc0123"
BR = dict(zip(LET, [(), (0,), (1,), (2,), (3,), (0, 0), (0, 1), (0, 2), (0, 3)]))
SIZE = {c: 1 + sum(1 + k for k in BR[c]) for c in LET}

def tree(word):                       # the tree of v+'e', with its cap
    a = [[]]
    def add(p):
        a.append([p]); a[p].append(len(a) - 1); return len(a) - 1
    s = 0
    for c in word:
        s = add(s)
        for k in BR[c]:
            b = add(s)
            for _ in range(k): add(b)
    return a

def ahu(a, v, p): return "(" + "".join(sorted(ahu(a, u, v) for u in a[v] if u != p)) + ")"
def canon(a):
    d = [len(x) for x in a]; layer = [i for i in range(len(a)) if d[i] <= 1]; left = len(a)
    while left > 2:
        left -= len(layer); nx = []
        for v in layer:
            for u in a[v]:
                d[u] -= 1
                if d[u] == 1: nx.append(u)
        layer = nx
    return min(ahu(a, c, -1) for c in layer)

def in_class(a):                      # decided on every path of the tree
    n = len(a)
    def paths():
        for s in range(n):
            st = [(s, [s])]
            while st:
                v, p = st.pop()
                if p[0] <= p[-1]: yield p
                for u in a[v]:
                    if len(p) < 2 or u != p[-2]: st.append((u, p + [u]))
    for p in paths():
        P = set(p); ok = True
        for s in p:
            br = []
            for b in a[s]:
                if b in P: continue
                below = [w for w in a[b] if w != s]
                if any(len(a[w]) > 1 for w in below): ok = False
                br.append(len(below))
            if len(br) > 2 or (len(br) == 2 and 0 not in br) or any(k > 3 for k in br): ok = False
            if not ok: break
        if ok: return True
    return False

def words(limit, v="", n=1):          # v with 1 + node counts = n; the tree of v+'e' has n+1 nodes
    yield v, n + 1
    for c in LET:
        if n + SIZE[c] + 1 <= limit: yield from words(limit, v + c, n + SIZE[c])

N = int(sys.argv[1]) if len(sys.argv) > 1 else 17
P = int(sys.argv[2]) if len(sys.argv) > 2 else 20
byw = {}
for v, n in words(N): byw.setdefault(n, set()).add(canon(tree(v + "e")))
level = [[[1], [0]]]; bad = 0
for n in range(2, N + 1):
    if n > 2:
        nxt = {}
        for a in level:
            for p in range(len(a)):
                if len(a[p]) < 4:
                    b = [list(x) for x in a]; b[p].append(len(b)); b.append([p]); nxt.setdefault(canon(b), b)
        level = list(nxt.values())
    cl = {canon(a) for a in level if in_class(a)}
    ok = cl == byw.get(n, set()); bad += not ok
    print("%2d nodes: %6d trees with at most 4 edges per node, %6d in the class, %6d from words: %s" % (n, len(level), len(cl), len(byw[n]), "equal" if ok else "DIFFERENT"), flush=True)

def form(v):                          # x0 y1 x1 ... yt xt with t odd
    return len(v) % 2 == 1 and (len(v) // 2) % 2 == 1 and all(c in ("e0" if i % 2 == 0 else "ac") for i, c in enumerate(v))
def parity(a):
    col = [0] * len(a)
    for i in range(1, len(a)): col[i] = 1 - col[a[i][0]]
    for oc in (0, 1):
        if all((len(a[i]) % 2 == 1) == (col[i] == oc) for i in range(len(a))):
            m = len(a) - 1; l = col.count(oc)
            if (m * (m - 1) // 2 - l * (l - 1) // 2) % 2: return True
    return False
cnt = mis = yes = 0
for v, n in words(P):
    cnt += 1; x = parity(tree(v + "e")); yes += x; mis += x != form(v)
print("parity: %d words of at most %d nodes, %d with the property, %d mismatches with the word form" % (cnt, P, yes, mis))
sys.exit(1 if bad or mis else 0)
