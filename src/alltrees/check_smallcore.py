"""SMALLER.md, last section: a core with FEWER than k nodes.  Sums in Z_k.  Core numbered at random, the small
excess matched to the bunches by plain swapping, the other leaves in Hall blocks; the whole tree is recounted.
python3 check_smallcore.py     (under a minute)"""
import random
from collections import Counter, defaultdict
from check_inner import blocks

def run(k, i, size, rng, tries=30 * 10 ** 5):
    parent = [rng.randrange(r) if r else 0 for r in range(i)]      # random core
    t = [size(r, rng) for r in range(i)]
    deg = Counter(parent[1:]); 
    for r in range(i):
        if not t[r] and not deg[r]: t[r] = 1
    n = i + sum(t)
    tn = [(n + k - 1 - a) // k for a in range(k)]; tl = tn[:]; tl[0] -= 1
    for attempt in range(60 * k):
        x = [rng.randrange(k) for _ in range(i)]
        N, M = tn[:], tl[:]
        for v in x: N[v] -= 1
        for r in range(1, i): M[(x[r] + x[parent[r]]) % k] -= 1
        if (sum(-t[r] * x[r] for r in range(i)) - sum(a * (N[a] - M[a]) for a in range(k))) % k: continue
        s = min(min(N), min(M)) - 2
        if s >= 0: break
    else: return "no core"
    cap = Counter()
    for r in range(i): cap[-x[r] % k] += t[r]
    ys = [a for a in range(k) for _ in range(N[a] - s)]; ls = [a for a in range(k) for _ in range(M[a] - s)]
    rng.shuffle(ys); d = len(ys)
    use = Counter((y - l) % k for y, l in zip(ys, ls))
    bad = [p for p in range(d) if use[(ys[p] - ls[p]) % k] > cap[(ys[p] - ls[p]) % k]]
    cost = sum(max(0, use[z] - cap[z]) for z in use)
    for it in range(tries):
        if not cost: break
        while True:
            p = bad[rng.randrange(len(bad))]; z = (ys[p] - ls[p]) % k
            if use[z] > cap[z]: break
            bad.remove(p)
            if not bad: bad = [p for p in range(d) if use[(ys[p] - ls[p]) % k] > cap[(ys[p] - ls[p]) % k]]
        q = rng.randrange(d)
        old = [(ys[r] - ls[r]) % k for r in (p, q)]
        new = [(ys[q] - ls[p]) % k, (ys[p] - ls[q]) % k]
        delta = 0
        for w in old: delta -= use[w] > cap[w]; use[w] -= 1
        for w in new: use[w] += 1; delta += use[w] > cap[w]
        if delta < 0 or (delta == 0 and rng.random() < .5):
            ys[p], ys[q] = ys[q], ys[p]; cost += delta
            bad += [r for r in (p, q) if use[(ys[r] - ls[r]) % k] > cap[(ys[r] - ls[r]) % k]]
        else:
            for w in new: use[w] -= 1
            for w in old: use[w] += 1
    if cost: return "matching stuck"
    left = t[:]; nums = defaultdict(list); bucket = defaultdict(list)
    for r in range(i): bucket[-x[r] % k] += [r] * t[r]
    for z in bucket: rng.shuffle(bucket[z])
    for y, l in zip(ys, ls):
        r = bucket[(y - l) % k].pop(); nums[r].append(y)
    pool = [z for z in bucket for _ in bucket[z]]
    memo = {}
    for bl in blocks(pool, k, rng, memo):
        for z, y in bl: nums[bucket[z].pop()].append(y)
    cn = Counter(x); cl = Counter((x[r] + x[parent[r]]) % k for r in range(1, i))
    for r in range(i):
        assert len(nums[r]) == t[r]
        for y in nums[r]: cn[y] += 1; cl[(x[r] + y) % k] += 1
    assert all(cn[a] == tn[a] and cl[a] == tl[a] for a in range(k)), "recount"
    return "ok"

if __name__ == "__main__":
    rng = random.Random(1)
    sizes = {"all about k/2": lambda k: lambda r, g: g.randrange(k // 4, 3 * k // 4),
             "any size < k": lambda k: lambda r, g: g.randrange(k),
             "half tiny": lambda k: lambda r, g: 1 if r % 2 else g.randrange(k)}
    for k in (31, 61, 101):
        for i in (8, 15, 25, 40, k - 5):
            if i >= k: continue
            out = []
            for name, f in sizes.items():
                res = Counter(run(k, i, f(k), rng, 300000) for _ in range(3))
                out.append(f"{name}: {res['ok']}/3")
            print(f"k={k:3d} core={i:3d}:  " + "   ".join(out), flush=True)
