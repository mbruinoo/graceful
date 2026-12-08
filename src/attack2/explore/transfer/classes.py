"""E6: in diameter-4 chain sub-steps (pair x<y moved from h to A, x+y = h+A), classify every other
non-c bracket z by (position of its leaf end vs [x,y]) x (length vs S=len short, L=len long) and
(which side its arm is: top/bottom).  Which classes never occur?"""
import sys, random
from collections import Counter
from tlib import d4_search
rng = random.Random(int(sys.argv[2]) if len(sys.argv) > 2 else 1)
N = int(sys.argv[1]); c = Counter()
for t in range(N):
    k = rng.randint(2, 12); beta = rng.randint(0, 4)
    sv = [rng.randint(1, 9) for _ in range(k)]
    if (k + beta) % 2 == 0: beta += 1
    r = d4_search(sv, beta, rng=rng)
    if r is None: continue
    n, E, S, order = r
    kept = {a: [x for (p, x) in E if p == a] for a in S}
    holder = 0; pool = set(range(1, n + 1)) - set(S); done = set()
    for i, a in enumerate(order):
        A = S[i]; sig = holder + A
        pairs = [(x, sig - x) for x in sorted(pool) if x < sig - x and sig - x in pool]
        rng.shuffle(pairs); moved = set(); hold = set(pool)
        for (x, y) in pairs:
            if holder == 0: break
            others = list(done) + [(holder, w) for w in hold if w not in (x, y)] + [(A, w) for w in moved]
            Lh = abs(holder - x); Sh = abs(holder - y)
            if Lh < Sh: Lh, Sh = Sh, Lh
            for (arm, z) in others:
                lz = abs(arm - z)
                pos = 'in' if x < z < y else ('below' if z < x else 'above')
                lc = 'short' if lz < Sh else ('mid' if lz < Lh else 'long')
                side = 'same' if (arm > z) == (holder > x) else 'opp'
                c[(pos, lc, side)] += 1
            hold -= {x, y}; moved |= {x, y}
        holder = A
        for x in kept[A]: done.add((A, x))
        pool = pool - set(kept[A])
for k in sorted(c): print(k, c[k])
