#!/usr/bin/env python3
"""Lead: two stars (centres of degree d1, d2), adjacent or joined through one middle node, and random big trees.
  family.py            exact decisions for the two-star trees, then random trees with 2|A|, 3|A| nodes (and |A| to 64)."""
import subprocess, math, random, os
here = os.path.dirname(os.path.abspath(__file__))
def stars(d1, d2, mid):
    p = [-1]                                  # node 0 = first centre
    if mid: p += [0, 1]; y = 2
    else: p += [0]; y = 1
    p += [0] * (d1 - 1); p += [y] * (d2 - 1)
    return p
def decide(mods, trees, quick=False, timeout=60):
    inp = ''.join(' '.join(map(str, [len(t)] + t[1:])) + '\n' for t in trees)
    a = [os.path.join(here, 'cordial_exc'), '0'] + [str(m) for m in mods] + (['-q'] if quick else [])
    try: return subprocess.run(a, input=inp, capture_output=True, text=True, timeout=timeout).stdout.split()
    except subprocess.TimeoutExpired as ex: return (ex.stdout or b'').decode().split()
GROUPS = [[2,2],[2,2,2],[4,2],[3,3],[6,2],[2,2,2,2],[4,4],[4,2,2],[8,2],[6,3],[5,5],[3,3,3]]
import sys
if 'random' not in sys.argv:
    print('two stars: predicted NO <=> both degrees multiples of exp(A) (and n = |A| adjacent, |A|+1 middle; also |A|-1 middle if all factors 2)')
    for mods in GROUPS:
        k = math.prod(mods); e = math.lcm(*mods); two = e == 2
        for mid, n in [(0, k), (1, k+1), (1, k-1), (0, k+1), (1, k+2), (0, 2*k), (1, 2*k+1)]:
            pairs = [(d, n - mid - d) for d in range(2, n) if 2 <= n - mid - d <= d]
            if not pairs: continue
            out = decide(mods, [stars(a, b, mid) for a, b in pairs], timeout=40 if n <= k+2 else 10)
            bad = [p for p, o in zip(pairs, out) if o == 'NO']
            pred = [(a, b) for a, b in pairs if a % e == 0 and b % e == 0 and ((mid == 0 and n == k) or (mid == 1 and n == k+1) or (mid == 1 and n == k-1 and two))]
            done = pairs[:len(out)]
            print(mods, 'middle' if mid else 'adjacent', 'n=%d' % n, 'decided %d/%d' % (len(out), len(pairs)), 'NO', bad,
                  'as predicted' if bad == [p for p in pred if p in done] else 'DIFFERS from prediction %s' % pred, flush=True)
print('random trees (restarts only)')
rng = random.Random(5)
for mods in GROUPS + [[2]*5, [2]*6, [4,4,4], [8,8]]:
    k = math.prod(mods)
    for n in (k+2, 2*k, 3*k):
        trees = []
        for i in range(40):
            kind = i % 4
            if kind == 0: p = [-1] + [rng.randrange(j) for j in range(1, n)]                     # random attachment
            elif kind == 1: p = [-1] + [max(0, j - 1 - rng.randrange(2)) for j in range(1, n)]   # long and thin
            elif kind == 2: p = [-1] + [rng.randrange(min(j, 3)) for j in range(1, n)]           # few big hubs
            else: p = [-1] + [j - 1 for j in range(1, n)]                                        # path
            trees.append(p)
        out = decide(mods, trees, quick=True, timeout=25)
        print(mods, 'n=%d' % n, 'trees', len(out), 'yes', out.count('YES'), 'no', out.count('NO'), 'undecided', out.count('UNDECIDED'), flush=True)
