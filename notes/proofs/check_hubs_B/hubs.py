#!/usr/bin/env python3
"""Reader B's check of the hubs theorem, written from the statement and rule on BELOW_SQRT.md
(not from below.py or the referee's programs).  Tree: a root, sigma hubs, at each hub >= 1 pieces,
every piece a tree on g >= 2 nodes joined to its hub at one node.  Claim: max_t |e(t)| <= g+4.
Controls (mode != 'rule') must break that bound somewhere."""
import itertools, random, sys

def colours(g, edges, top):
    adj = [[] for _ in range(g)]
    for a, b in edges: adj[a].append(b); adj[b].append(a)
    col = [None]*g; col[top] = 0; st = [top]
    while st:
        u = st.pop()
        for v in adj[u]:
            if col[v] is None: col[v] = 1-col[u]; st.append(v)
    assert None not in col and len(edges) == g-1
    return col

def build(g, hubs, mode="rule", order="low", rng=None, proofchecks=True, keep=None):
    """hubs: list (per hub) of lists of pieces; piece = (edges, joining node).  Returns max |e|."""
    sigma = len(hubs); k = sum(map(len, hubs)); n = 1 + sigma + k*g; N = k*g
    hubnum = [j if mode == "forward" else sigma-1-j for j in range(sigma)]
    num = list(hubnum) + [n-1]
    lengths = [n-1-h for h in hubnum]
    assert sorted(lengths) == list(range(N+1, N+sigma+1))
    P = Q = ell = i = 0; lastU = -10**18
    for j, pieces in enumerate(hubs):
        assert pieces
        for edges, r in pieces:
            col = colours(g, edges, r)
            gD = g*ell - P - j
            if mode == "allbottom": low = True
            elif mode == "noshift": low = g*ell < P
            elif mode == "alternate": low = i % 2 == 0
            else: low = g*ell < P + j
            if mode == "rule" and proofchecks:
                assert -g <= gD <= g, "D out of [-1,1]"
                assert Q - j >= lastU, "U fell"
                lastU = Q - j
            A = [v for v in range(g) if (col[v] == 0) == low]   # go to the bottom
            B = [v for v in range(g) if (col[v] == 0) != low]
            for S in (A, B):
                if order == "rand": rng.shuffle(S)
                elif order == "high": S.sort(key=lambda v: v == r)
                else: S.sort(key=lambda v: v != r)
            place = {}
            for x, v in enumerate(A): place[v] = sigma+P+x
            for x, v in enumerate(B): place[v] = n-2-Q-x
            for a, b in edges:
                d = abs(place[a]-place[b])
                assert N+1-(i+1)*g <= d <= N-1-i*g
                lengths.append(d)
            d = place[r] - hubnum[j]
            if mode != "forward":
                if low: assert P+j+1 <= d <= P+j+g
                else:   assert N-(Q-j)-g+1 <= d <= N-(Q-j)
            lengths.append(d)
            num += place.values()
            if keep is not None: keep.append((j, edges, r, [place[v] for v in range(g)], low))
            P += len(A); Q += len(B); ell += low; i += 1
    assert sorted(num) == list(range(n)), "not one-to-one"
    assert len(lengths) == n-1
    cnt = [0]*n
    for d in lengths: cnt[d] += 1
    L = worst = 0
    for t in range(n):
        L += cnt[t]; worst = max(worst, abs(t-L))
    lengths.sort()
    assert max(abs(d-x-1) for x, d in enumerate(lengths)) <= worst   # sorted-length form
    return worst

def piece(g, a, rng=None):
    """a tree on g nodes whose joining node 0 has a colour class of size a."""
    A = list(range(a)); B = list(range(a, g))
    if rng is None:
        return ([(0, b) for b in B] + [(x, B[0]) for x in A[1:]], 0)
    ins, edges = [0], []
    rest = A[1:] + B[1:]; rng.shuffle(rest)
    edges.append((0, B[0])); ins.append(B[0])
    for v in rest:
        u = rng.choice([u for u in ins if (u < a) != (v < a)]); edges.append((u, v)); ins.append(v)
    return (edges, 0)

def compositions(k):
    for m in range(1 << (k-1)):
        c = [1]
        for b in range(k-1):
            if m >> b & 1: c.append(1)
            else: c[-1] += 1
        yield c

def exhaustive():
    total = 0; worst = {}
    for g, kmax in ((2, 14), (3, 10), (4, 8), (5, 6), (7, 5)):
        ps = {a: piece(g, a) for a in range(1, g)}
        for k in range(1, kmax+1):
            for comp in compositions(k):
                for sizes in itertools.product(range(1, g), repeat=k):
                    it = iter(sizes)
                    hubs = [[ps[next(it)] for _ in range(c)] for c in comp]
                    for order in ("low", "high"):
                        w = build(g, hubs, order=order)
                        worst[g] = max(worst.get(g, 0), w); assert w <= g+4; total += 1
        print(f"exhaustive g={g}, k<={kmax}: worst |e| = {worst[g]} (bound {g+4})", flush=True)
    print("exhaustive numberings:", total)

def family(name, g, k, rng):
    if name in ("onehub",): comp = [k]
    elif name == "allsingle": comp = [1]*k
    elif name == "halfhalf": comp = [1]*(k//2) + [k-k//2]
    elif name == "bigfirst": comp = [k-k//2] + [1]*(k//2)
    else:
        comp = []; s = 0
        while s < k:
            c = min(k-s, rng.choice([1, 1, 2, 5, 50, int(k**.5)+1])); comp.append(c); s += c
    kind = rng.choice(["small", "big", "mix", "halves", "block"])
    def size(i, j):
        if kind == "small": return 1
        if kind == "big": return g-1
        if kind == "mix": return rng.randint(1, g-1)
        if kind == "halves": return 1 if i < k//2 else g-1
        return 1 if j % 2 else g-1
    hubs = []; i = 0
    for j, c in enumerate(comp):
        hubs.append([piece(g, size(i+x, j), rng) for x in range(c)]); i += c
    return hubs

def main():
    exhaustive()
    rng = random.Random(7)
    names = ["onehub", "allsingle", "halfhalf", "bigfirst", "random"]
    worst = {}
    for trial in range(6000):
        g = rng.choice([2, 3, 4, 7, 20, 100]); k = rng.randint(1, 200 if g < 20 else 40)
        w = build(g, family(rng.choice(names), g, k, rng), order="rand", rng=rng)
        assert w <= g+4; worst[g] = max(worst.get(g, 0), w)
    print("random, 6000 trees: worst by g", dict(sorted(worst.items())))
    for g, k in ((2, 500000), (3, 300000), (30, 10000)):
        for name in names:
            w = build(g, family(name, g, k, rng), order="rand", rng=rng); assert w <= g+4
            print(f"large g={g} k={k} {name}: |e| = {w}")
    for mode in ("forward", "allbottom", "noshift", "alternate"):
        bad = 0; big = 0
        for g in (2, 3, 5):
            for name in names:
                for _ in range(4):
                    w = build(g, family(name, g, 2000, rng), mode=mode, order="rand", rng=rng)
                    bad += w > g+4; big = max(big, w)
        print(f"control {mode}: {bad} of 60 trees above g+4, largest |e| = {big}")
        assert bad, "control did not fail"

if __name__ == "__main__": main()
