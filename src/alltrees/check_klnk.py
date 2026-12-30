"""Runs the construction of KLNK.md (Z_k, sums and differences) on whole trees and recounts: core at random,
excess matched to the leaves by augmenting paths (KLNK section 2), the other leaves in Hall blocks.
python3 check_klnk.py      (about a minute)"""
import random
from collections import Counter, defaultdict, deque
from check_inner import blocks

def match(a, b, cap, k, lam, rng):
    """pairs (y, l): y used a[y] times, l used b[l] times, difference z = y - l used at most cap[z] times"""
    freeA, freeB = a[:], b[:]; load = Counter(); pairs = Counter()        # pairs[y, l]
    partners = defaultdict(Counter)                                       # l -> y's matched to l
    d = sum(a); done = 0; longest = 0
    while done < d:
        good = [z for z in cap if load[z] + lam <= cap[z]]; rng.shuffle(good)
        prev_l, prev_y = {}, {}
        Q = deque(y for y in range(k) if freeA[y]); seen = set(Q); end = None
        while Q and end is None:                      # breadth first: y -(new)-> l -(matched)-> y'
            y = Q.popleft()
            for z in good:
                l = (y - z) % k
                if l in prev_l: continue
                prev_l[l] = y
                if freeB[l]: end = l; break
                for y2 in partners[l]:
                    if y2 not in seen: seen.add(y2); prev_y[y2] = l; Q.append(y2)
        if end is None:
            assert lam > 1, "no augmenting path"
            lam = 1; continue                     # below the theorem's sizes: use every pattern that is not full
        l = end; freeB[l] -= 1; new = 0
        while True:
            y = prev_l[l]; new += 1
            pairs[y, l] += 1; partners[l][y] += 1; load[(y - l) % k] += 1
            if y not in prev_y: freeA[y] -= 1; break
            l = prev_y[y]
            pairs[y, l] -= 1; partners[l][y] -= 1; load[(y - l) % k] -= 1
            if not partners[l][y]: del partners[l][y]
        longest = max(longest, new); done += 1
    assert all(load[z] <= cap.get(z, 0) for z in load), "a pattern over-used"
    return [(y, l) for (y, l), c in pairs.items() for _ in range(c)], longest

def label(parent, t, k, rng, sums, M0=2):
    i = len(parent); n = i + sum(t); col = [0] * i
    for r in range(1, i): col[r] = 1 - col[parent[r]]
    if sums: tn = [(n + k - 1 - x) // k for x in range(k)]; tl = tn[:]; tl[0] -= 1
    else: tn = [len(range(x, n, k)) for x in range(k)]; tl = [len(range(l or k, n, k)) for l in range(k)]
    bear = [r for r in range(i) if t[r]]
    if not sums:
        top = 1 - max((0, 1), key=lambda c: sum(min(t[r], k) for r in bear if col[r] == c))   # colour of J's leaves
        col = [c ^ top for c in col]                                                        # 0 = top from here
    S = bear if sums else [r for r in bear if col[r] == 1]         # parents of top leaves
    B = [] if sums else [r for r in bear if col[r] == 0]           # parents of bottom leaves
    spare = Counter(); want = sum(t[r] for r in B) % k
    for r in B:
        take = min(want, t[r]); spare[r] += take; want -= take
    E = [r for r in B for _ in range(spare[r])]
    sg = -1 if sums else 1
    val = lambda r, x, y: (x + y) % k if sums else ((x - y) if col[r] == 0 else (y - x)) % k
    for attempt in range(100 * k * k):
        x = [rng.randrange(k) for _ in range(i)]; xe = [rng.randrange(k) for _ in E]
        if sum((t[r] - spare[r]) * x[r] for r in B) % k: continue
        N, Ml = tn[:], tl[:]
        for v in x: N[v] -= 1
        for r in range(1, i): Ml[val(r, x[r], x[parent[r]])] -= 1
        bl = sum(t[r] - spare[r] for r in B) // k
        for r, y in zip(E, xe):
            N[y] -= 1; Ml[(x[r] - y) % k] -= 1
        for c in range(k): N[c] -= bl; Ml[c] -= bl
        if (sum(t[r] * sg * x[r] for r in S) - sum(c * (N[c] - Ml[c]) for c in range(k))) % k: continue
        s = min(min(N), min(Ml)) - M0
        if s >= 0: break
    else: raise AssertionError("no core")
    cap = Counter()
    for r in S: cap[sg * x[r] % k] += t[r]
    pairs, longest = match([v - s for v in N], [v - s for v in Ml], cap, k, 3, rng)
    nums = defaultdict(list)
    for r, y in zip(E, xe): nums[r].append(y)
    bucket = defaultdict(list)
    for r in S: bucket[sg * x[r] % k] += [r] * t[r]
    for z in bucket: rng.shuffle(bucket[z])
    for y, l in pairs: nums[bucket[(y - l) % k].pop()].append(y)
    memo = {}
    for ps, group in ((bucket, S), (None, B)):
        if ps is None:
            ps = defaultdict(list)
            for r in B: ps[x[r]] += [r] * (t[r] - spare[r])
        for blk in blocks([z for z in ps for _ in ps[z]], k, rng, memo):
            for z, y in blk: nums[ps[z].pop()].append(y)
    cn = Counter(x); cl = Counter(val(r, x[r], x[parent[r]]) for r in range(1, i))
    leafval = lambda r, y: (x[r] + y) % k if sums else ((x[r] - y) if col[r] == 0 else (y - x[r])) % k
    for r in range(i):
        assert len(nums[r]) == t[r]
        for y in nums[r]: cn[y] += 1; cl[leafval(r, y)] += 1
    assert all(cn[c] == tn[c] and cl[c] == tl[c] for c in range(k)), "recount"
    return longest

if __name__ == "__main__":
    rng = random.Random(1)
    cores = {"random": lambda i, g: [g.randrange(r) if r else 0 for r in range(i)],
             "path": lambda i, g: [max(r - 1, 0) for r in range(i)],
             "binary": lambda i, g: [max((r - 1) // 2, 0) for r in range(i)]}
    sizes = {"about k/2": lambda k, g: g.randrange(k // 4, 3 * k // 4), "any < k": lambda k, g: g.randrange(k),
             "half single": lambda k, g: 1 if g.random() < .5 else g.randrange(k),
             "few heavy": lambda k, g: 6 * k if g.random() < .15 else 1}
    for k in (11, 31, 53):
        for i in sorted({60, 120, max(200, 3 * k)}):
            good = total = worst = 0; failed = Counter()
            for cname, core in cores.items():
                for sname, f in sizes.items():
                    for sums in (True, False):
                        par = core(i, rng); t = [f(k, rng) for _ in range(i)]
                        deg = Counter(par[1:])
                        for r in range(i):
                            if not deg[r] and not t[r]: t[r] = 1
                        total += 1
                        try: worst = max(worst, label(par, t, k, rng, sums)); good += 1
                        except AssertionError as e: failed[sname, str(e)] += 1
            print(f"k={k:3d} core={i:3d}: {good}/{total} labelled and recounted, longest path {worst}"
                  + (f"; failed {dict(failed)}" if failed else ""), flush=True)
