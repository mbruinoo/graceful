"""How far does the construction go at k = n/C?  Bounded degree (at most 3), 2000 nodes.
Run: python3 slack_scan.py  (under 3 minutes)."""
import random
from collections import Counter
from check_hall import finish, hall, zero_block
from check_two import finish_tree

def bushy(n, rng):
    """random tree, at most 3 edges per node, parents before children"""
    parent = [0]; deg = [0]; open_ = [0]
    for v in range(1, n):
        i = rng.randrange(len(open_)); p = open_[i]
        parent.append(p); deg.append(1); deg[p] += 1; open_.append(v)
        if deg[p] == 3: open_[i] = open_[-1]; open_.pop()
    return parent

def stringy(n, seg, rng):
    """random tree with at most 3 edges per node, every edge drawn out into seg edges"""
    adj = [[]]; ends = [0]
    while len(adj) < n:
        v = rng.choice([e for e in ends if len(adj[e]) < 3])
        for i in range(seg):
            adj.append([v]); adj[v].append(len(adj) - 1); v = len(adj) - 1
        ends.append(v)
    return adj

def balanced_core(parent, k, rng, moves=1500000):
    """many-leaf trees: number the core by descent (not at random) until the wanted counts
    are flat, then finish the leaves as in section 8.  Returns 'ok' or the step that failed."""
    n = len(parent); deg = [0] * n; col = [0] * n; nb = [[] for _ in range(n)]
    for v in range(1, n):
        p = parent[v]; deg[v] += 1; deg[p] += 1; col[v] = 1 - col[p]; nb[v].append(p); nb[p].append(v)
    leaves = [v for v in range(1, n) if deg[v] == 1]
    top = max((0, 1), key=lambda c: sum(col[v] == c for v in leaves))
    I = [v for v in leaves if col[v] == top]; Is = set(I); q = len(I)
    R = [v for v in range(n) if v not in Is]
    cn = [[w for w in nb[v] if w not in Is] for v in range(n)]
    x = [None] * n
    for v in R: x[v] = rng.randrange(k)
    ln = lambda a, b: ((x[a] - x[b]) if col[a] == top else (x[b] - x[a])) % k
    N = [len(range(y, n, k)) for y in range(k)]
    M = [len(range(l or k, n, k)) for l in range(k)]
    for v in R:
        N[x[v]] -= 1
        for w in cn[v]:
            if w > v: M[ln(v, w)] -= 1
    goal = q / k
    def shift(C, i, s, d):          # change C[i] by s, add the change in squared distance
        d[0] += 2 * s * (C[i] - goal) + 1; C[i] += s
    def move(v, new):
        d = [0]; old = x[v]
        shift(N, old, 1, d); [shift(M, ln(v, w), 1, d) for w in cn[v]]
        x[v] = new
        shift(N, new, -1, d); [shift(M, ln(v, w), -1, d) for w in cn[v]]
        return d[0]
    seen = Counter(); parts = Counter()
    for it in range(moves):
        v = R[rng.randrange(len(R))]; old = x[v]; new = rng.randrange(k)
        if new == old: continue
        if move(v, new) > 0: move(v, old)
        if it % 5000 == 4999:
            s = min(N + M)
            if s < 0: seen['counts below 0'] += 1; continue
            z = {u: x[parent[u]] for u in I}
            if (sum(z.values()) + sum(l * M[l] for l in range(k)) - sum(y * N[y] for y in range(k))) % k: seen['sum condition'] += 1; [move(R[rng.randrange(len(R))], rng.randrange(k)) for _ in range(3)]; continue
            A = [y for y in range(k) for _ in range(N[y] - s)]
            B = [l for l in range(k) for _ in range(M[l] - s)]
            have = Counter(z.values())
            rng.shuffle(B)
            need = Counter((y - l) % k for y, l in zip(A, B))
            def over(w): return max(0, need[w] - have[w])
            bad = sum(over(w) for w in need)
            for t in range(100000):       # swap partners until every pattern asked for exists
                if not bad: break
                i, j = rng.randrange(len(A)), rng.randrange(len(B))
                if i == j: continue
                ws = [(A[i] - B[i]) % k, (A[j] - B[j]) % k, (A[i] - B[j]) % k, (A[j] - B[i]) % k]
                before = sum(over(w) for w in set(ws))
                for w, c in zip(ws, (-1, -1, 1, 1)): need[w] += c
                after = sum(over(w) for w in set(ws))
                if after <= before: B[i], B[j] = B[j], B[i]; bad += after - before
                else:
                    for w, c in zip(ws, (-1, -1, 1, 1)): need[w] -= c
            if bad: seen['pattern missing'] += 1; parts.update(d=len(A), bad=bad, runs=1, unused=k - len(set(z.values()))); continue
            by = {}
            for u in I: by.setdefault(z[u], []).append(u)
            for y, l in zip(A, B): x[by[(y - l) % k].pop()] = y
            rest = [(u, z[u]) for w in by for u in by[w]]
            rng.shuffle(rest)
            while rest:
                if len(rest) >= 2 * k: block, rest = zero_block(rest, k)
                else: block, rest = rest, []
                for (u, _), y in zip(block, hall([w for _, w in block], k, rng)): x[u] = y
            c1 = Counter(x); c2 = Counter(ln(v, parent[v]) for v in range(1, n))
            assert all(c1[r] == len(range(r, n, k)) and c2[r] == len(range(r or k, n, k)) for r in range(k))
            return "ok"
    r = max(seen, key=seen.get)
    if parts["runs"]:
        r += " (excess pairs %d, unplaceable %d, numbers with no free node %d)" % tuple(
            parts[w] // parts["runs"] for w in ("d", "bad", "unused"))
    return r

if __name__ == "__main__":
    rng = random.Random(1); n = 2000; T = 10
    for C in (50, 20, 10):
        k = n // C
        for name, run in (("bushy, as proved (section 8)", lambda: finish(n, bushy(n, rng), k, rng)),
                          ("stringy, as proved (section 9)", lambda: finish_tree(stringy(n, 12, rng), k, rng))):
            got = Counter()
            for t in range(T):
                r = run(); ok = r is True or (isinstance(r, tuple) and r[0] is True)
                if ok: got["ok"] += 1
                else:
                    why = r[1] if isinstance(r, tuple) else r
                    got[why[0][0]] += 1
            print(f"C={C} k={k} {name}: {dict(got)}", flush=True)
        got = Counter(balanced_core(bushy(n, rng), k, rng) for t in range(T))
        print(f"C={C} k={k} bushy, core numbered by descent: {sum(v for w, v in got.items() if w == 'ok')} of {T}", flush=True)
        for w, v in got.items():
            if w != "ok": print(f"      {v}: {w}")
    print("done (every success recounted)")
