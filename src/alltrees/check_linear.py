"""LINEAR.md on whole trees, A = Z_k, sums: inner nodes numbered one at a time with capped loads, the flat targets
chosen to meet the sum condition, excess matched by augmenting paths, the rest in Hall blocks.
Random cores with sqrt(k) leaves per node (the brief's family) or one leaf per node.
k = 32, C = 10: whole trees, recounted. Otherwise only the matching (the step that is new), capacities checked.
python3 check_linear.py      (a few minutes; far below the theorem's sizes)"""
import random, math
from collections import Counter, defaultdict, deque
from check_inner import blocks
def match(a, b, cap, k, lam, rng):
    """check_klnk's augmenting paths, but a path never asks a pattern for more than it has spare
    (the change that KLNK section 1 makes with its margin of lambda)"""
    freeA, freeB = a[:], b[:]; load = Counter(); pairs = Counter(); partners = defaultdict(Counter)
    longest = 0
    for done in range(sum(a)):
        good = [z for z in cap if load[z] < cap[z]]; rng.shuffle(good)
        prev_l, prev_y, used = {}, {}, {}
        Q = deque(y for y in range(k) if freeA[y]); seen = set(Q); end = None
        for y in Q: used[y] = {}
        while Q and end is None:
            y = Q.popleft()
            for z in good:
                l = (y - z) % k
                if l in prev_l or load[z] + used[y].get(z, 0) >= cap[z]: continue
                prev_l[l] = y
                if freeB[l]: end = l; break
                for y2 in partners[l]:
                    if y2 not in seen:
                        seen.add(y2); prev_y[y2] = l; Q.append(y2)
                        u = dict(used[y]); u[z] = u.get(z, 0) + 1; u[(y2 - l) % k] = u.get((y2 - l) % k, 0) - 1
                        used[y2] = u
        assert end is not None, "no augmenting path"
        l = end; freeB[l] -= 1; new = 0
        while True:
            y = prev_l[l]; new += 1
            pairs[y, l] += 1; partners[l][y] += 1; load[(y - l) % k] += 1
            if y not in prev_y: freeA[y] -= 1; break
            l = prev_y[y]
            pairs[y, l] -= 1; partners[l][y] -= 1; load[(y - l) % k] -= 1
            if not partners[l][y]: del partners[l][y]
        longest = max(longest, new)
    assert all(load[z] <= cap.get(z, 0) for z in load), "a pattern over-used"
    return [(y, l) for (y, l), c in pairs.items() for _ in range(c)], longest

def label(parent, t, k, rng, full=True):
    """A = Z_k. Number the inner nodes one at a time, never using a number or a sum more than cap times;
    then choose WHICH numbers / sums get the extra use (both are free for A-cordial) so that the sum condition holds"""
    i = len(parent); n = i + sum(t)
    cap = max(2, -(-4 * i // k))                          # then at most half the elements are ever full
    U, V, x = Counter(), Counter(), []
    for r in range(i):
        while True:
            a = rng.randrange(k)
            if U[a] < cap and (r == 0 or V[(a + x[parent[r]]) % k] < cap): break
        x.append(a); U[a] += 1
        if r: V[(a + x[parent[r]]) % k] += 1
    E = Counter(parent[1:]); phi = sum((E[r] + (1 if r else 0) + t[r] - 1) * x[r] for r in range(i)) % k
    def target(total):                                    # flat counts with a random choice of the extras
        base, m = divmod(total, k); extra = set(rng.sample(range(k), m))
        return [base + (a in extra) for a in range(k)]
    for _ in range(200 * k):
        tn, tl = target(n), target(n - 1)
        if (sum(a * (tl[a] - tn[a]) for a in range(k)) - phi) % k == 0: break
    else: raise AssertionError("no target")
    N = [tn[a] - U[a] for a in range(k)]; M = [tl[a] - V[a] for a in range(k)]
    s = min(min(N), min(M))
    assert s >= 0, "counts not reachable"
    have = Counter()
    for r in range(i): have[-x[r] % k] += t[r]
    pairs, longest = match([v - s for v in N], [v - s for v in M], have, k, 2, rng)
    if not full: return len(pairs), longest              # match() has checked the capacities
    nums = defaultdict(list)
    bucket = defaultdict(list)
    for r in range(i): bucket[-x[r] % k] += [r] * t[r]
    for z in bucket: rng.shuffle(bucket[z])
    for y, l in pairs: nums[bucket[(y - l) % k].pop()].append(y)
    for blk in blocks([z for z in bucket for _ in bucket[z]], k, rng, {}):
        for z, y in blk: nums[bucket[z].pop()].append(y)
    cn = Counter(x); cl = Counter((x[r] + x[parent[r]]) % k for r in range(1, i))
    for r in range(i):
        assert len(nums[r]) == t[r]
        for y in nums[r]: cn[y] += 1; cl[(x[r] + y) % k] += 1
    assert all(cn[a] == tn[a] and cl[a] == tl[a] for a in range(k)), "recount"
    return len(pairs), longest

if __name__ == "__main__":
    rng = random.Random(1)
    for k in (32, 64, 128, 256):
        r = math.isqrt(k)
        for C in (3, 10):
            for name, i, b in (("sqrt(k) leaves each", C * r, r), ("one leaf each", C * k // 2, 1)):
                res = 0; why = Counter(); d = longest = 0
                for trial in range(3):
                    par = [rng.randrange(v) if v else 0 for v in range(i)]
                    try:
                        dd, ll = label(par, [b] * i, k, rng, full=k == 32 and C == 10); res += 1; d = max(d, dd); longest = max(longest, ll)
                    except AssertionError as e: why[str(e)] += 1
                print(("whole tree " if k == 32 and C == 10 else "matching   ") + f"k={k:5d} C={C:3d}: {i:5d} inner nodes, {name:20s}: {res}/3 labelled and counted"
                      f" (up to {d} excess pairs, longest path {longest})" + (f"; failed {dict(why)}" if why else ""), flush=True)
