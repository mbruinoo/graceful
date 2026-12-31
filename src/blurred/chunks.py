"""The layout of WRITEUP.md section 2, run on real trees and recounted from the definition.
usage: python3 chunks.py n D C s [shape] [seed]     shape: random | binary | path | caterpillar"""
import sys, random

def tree(n, D, shape, rng):
    par = [-1] * n
    if shape == "binary":
        for i in range(1, n): par[i] = (i - 1) // (D - 1)
    elif shape == "path":
        for i in range(1, n): par[i] = i - 1
    elif shape == "caterpillar":
        spine = [0]
        for i in range(1, n):
            if i % (D - 1) == 0: par[i] = spine[-1]; spine.append(i)
            else: par[i] = spine[-1]
    else:
        deg = [0] * n; open_ = [0]
        for i in range(1, n):
            k = rng.randrange(len(open_)); p = open_[k]; par[i] = p; deg[p] += 1; deg[i] = 1
            if deg[p] >= D: open_[k] = open_[-1]; open_.pop()
            open_.append(i)
    return par

def chunks(par, s):
    """Lemma 1: chunks of exactly s nodes, each a few whole subtrees of what is left; the last is the rest."""
    n = len(par); kids = [[] for _ in range(n)]
    for i in range(1, n): kids[par[i]].append(i)
    order = [0]
    for u in order: order.extend(kids[u])
    size = [1] * n
    for u in reversed(order[1:]): size[par[u]] += size[u]
    alive = [True] * n; out = []; most = 0
    def take(u):
        got = [u]
        for x in got: got.extend(c for c in kids[x] if alive[c])
        for x in got: alive[x] = False
        p = par[u]
        while p >= 0: size[p] -= len(got); p = par[p]   # slow on paths; fine at these sizes
        return got
    while size[0] > s:
        k = s; ch = []; parts = 0; v = 0
        while k:
            if size[0] == k: ch += take(0); parts += 1; break
            v = 0                                    # walk down to a deepest node with more than k below
            while True:
                big = max((c for c in kids[v] if alive[c]), key=size.__getitem__)
                if size[big] > k: v = big
                else: break
            got = take(big); ch += got; k -= len(got); parts += 1
        most = max(most, parts); out.append(ch)
    rest = [u for u in order if alive[u]]
    return out, rest, most

def layout(par, parts, rest, rng):
    n = len(par); col = [0] * n
    for i in range(1, n): col[i] = 1 - col[par[i]]   # par[i] < i for every shape above
    slots = parts[:]; rng.shuffle(slots); slots.append(rest)
    f = [None] * n; P = Q = 0
    for ch in slots:
        cls = [[u for u in ch if col[u] == 0], [u for u in ch if col[u] == 1]]
        cls.sort(key=len)                            # cls[1] is the larger class
        low, high = (cls[1], cls[0]) if P <= Q else (cls[0], cls[1])
        for u in low: f[u] = P; P += 1
        for u in high: f[u] = n - 1 - Q; Q += 1
    return f

if __name__ == "__main__":
    n, D, C, s = map(int, sys.argv[1:5])
    shape = sys.argv[5] if len(sys.argv) > 5 else "random"
    rng = random.Random(int(sys.argv[6]) if len(sys.argv) > 6 else 1)
    par = tree(n, D, shape, rng)
    parts, rest, most = chunks(par, s)
    f = layout(par, parts, rest, rng)
    assert sorted(f) == list(range(n))
    cnt = [0] * ((n - 2) // C + 1)
    for i in range(1, n): cnt[(abs(f[i] - f[par[i]]) - 1) // C] += 1
    want = [C] * len(cnt); want[-1] = n - 1 - C * (len(cnt) - 1)
    dev = [(c - w) / C for c, w in zip(cnt, want)]
    print(f"{shape:11s} n={n} D={D} C={C} s={s} subtrees/chunk<={most} blocks={len(cnt)} "
          f"count/C from {1+min(dev):.3f} to {1+max(dev):.3f} (last block scaled)")
