"""EXACT.md: depth-first order (largest branch last), one colour numbered from 0 up, the other from n-1 down,
then local swaps of numbers at each block boundary.  Recounted from the definition at the end.
usage: python3 exact.py n shape C [seed]      shape: random3 random4 binary path comb broom"""
import sys, random

def tree(n, shape, rng):
    par = [-1] * n
    if shape == "path":
        for i in range(1, n): par[i] = i - 1
    elif shape == "binary":
        for i in range(1, n): par[i] = (i - 1) // 2
    elif shape == "comb":            # a spine with a bare leg of 30 nodes at every 31st node
        spine = 0
        for i in range(1, n):
            k = i % 31
            if k == 1: par[i] = spine
            elif k: par[i] = i - 1
            else: par[i] = spine; spine = i
    elif shape == "broom":           # long bare paths joined as a complete binary tree
        L = 500; m = n // L + 1
        for i in range(1, n):
            b, k = divmod(i, L)
            par[i] = i - 1 if k else ((b - 1) // 2) * L + L - 1
    else:
        D = int(shape[-1]); deg = [0] * n; open_ = [0]
        for i in range(1, n):
            k = rng.randrange(len(open_)); p = open_[k]; par[i] = p; deg[p] += 1; deg[i] = 1
            if deg[p] >= D: open_[k] = open_[-1]; open_.pop()
            open_.append(i)
    return par

def run(n, shape, C, seed=1, quiet=False):
    rng = random.Random(seed); par = tree(n, shape, rng)
    nb = [[] for _ in range(n)]; kids = [[] for _ in range(n)]
    for i in range(1, n): kids[par[i]].append(i); nb[i].append(par[i]); nb[par[i]].append(i)
    order = [0]
    for u in order: order.extend(kids[u])
    size = [1] * n; col = [0] * n
    for u in reversed(order[1:]): size[par[u]] += size[u]
    for u in order[1:]: col[u] = 1 - col[par[u]]
    pre = []; st = [0]
    while st:
        u = st.pop(); pre.append(u)
        st.extend(sorted(kids[u], key=lambda c: -size[c]))      # smallest is popped first
    x = [0] * n; low = high = 0
    for u in pre:
        if col[u] == 0: x[u] = low; low += 1
        else: x[u] = n - 1 - high; high += 1
    at = [None] * n
    for u in range(n): at[x[u]] = u
    pos = [0] * n
    for k, u in enumerate(pre): pos[u] = k
    # block boundaries t: lengths (t, next] ; keep those at distance >= C/4 from both ends
    bounds = [t for t in range(C, n - 1, C) if t >= C // 4 and n - 1 - t >= C // 4]
    N = [0] * (n + 1)
    for i in range(1, n): N[abs(x[i] - x[par[i]])] += 1
    above = [0] * (n + 1)
    for L in range(n - 1, -1, -1): above[L] = above[L + 1] + N[L + 1] if L < n else 0
    E = {t: above[t] - (n - 1 - t) for t in bounds}
    worst = max((abs(e) for e in E.values()), default=0)
    used = set(); W = C // 4; fails = []; moves = {2: 0, 3: 0}
    bset = set(bounds)
    def effect(ch, t):
        """ch: node -> new number (one colour). change of #edges longer than t, or None if another boundary moves."""
        d = 0
        for u, y in ch.items():
            for w in nb[u]:
                a = abs(x[u] - x[w]); b = abs(y - x[w])
                lo, hi = (a, b) if a < b else (b, a)
                k = (lo + C - 1) // C * C                    # first multiple of C that is >= lo
                while k < hi:
                    if k != t and k in bset: return None
                    k += C
                d += (b > t) - (a > t)
        return d
    for t in bounds:
        K = n - 1 - t
        win = [u for u in pre[max(0, K - W): K + W]]
        tries = 0
        while E[t] and tries < 40000:
            tries += 1
            size_ = 2 if tries < 20000 or rng.random() < .5 else 3
            S = rng.sample(win, size_)
            if any(u in used or col[u] != col[S[0]] for u in S): continue
            ch = {S[i]: x[S[(i + 1) % size_]] for i in range(size_)}
            d = effect(ch, t)
            if d is None or abs(E[t] + d) >= abs(E[t]): continue
            for u, y in ch.items(): x[u] = y; used.add(u)
            E[t] += d; moves[size_] += 1
        if E[t]: fails.append((t, E[t]))
    # recount from the definition
    assert sorted(x) == list(range(n))
    cnt = {}
    for i in range(1, n):
        L = abs(x[i] - x[par[i]]); cnt[L] = cnt.get(L, 0) + 1
    cum = 0; bad = 0; s = sorted(bounds, reverse=True); L = n - 1
    for t in s:
        while L > t: cum += cnt.get(L, 0); L -= 1
        bad += cum != n - 1 - t
    print(f"{shape:8s} n={n} C={C}: boundaries {len(bounds)}, largest error before repair {worst}, "
          f"swaps {moves[2]}, 3-cycles {moves[3]}, boundaries still wrong {bad}")
    return bad

if __name__ == "__main__":
    run(int(sys.argv[1]), sys.argv[2], int(sys.argv[3]), int(sys.argv[4]) if len(sys.argv) > 4 else 1)
