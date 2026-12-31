"""EXACT_SPLIT.md section 1. (a) the exact split of Theorem A, in exact fractions; (b) section 2's law identity, integrated.
(c) the lower bound of section 1 against the misses recorded in one_plan9.out."""
import random
from fractions import Fraction as Fr

def split(L, low, high):
    """low, high: lists (offset, leaves), entry 0 = offset 0. Places y=0..L-1; a low node sends y to length y+off, a high one to L-1-y+off."""
    need_h = sum(Fr(c*abs(o), L-abs(o)) for o, c in low[1:]); need_l = sum(Fr(c*abs(o), L-abs(o)) for o, c in high[1:])
    if need_h > high[0][1] or need_l > low[0][1]: return None
    X = {}
    def put(end, i, y, w): X[end, i, y] = X.get((end, i, y), 0)+w
    for end, me in ((0, low), (1, high)):
        for i, (o, c) in enumerate(me):
            if i == 0: continue
            w = Fr(c, L-abs(o))
            for y in range(L):
                z = (y+o) if end == 0 else (L-1-y+o)
                if 0 <= z < L: put(end, i, y, w)
                else: put(1-end, 0, y, w)
    for y in range(L):
        put(0, 0, y, Fr(low[0][1]-need_l, L)); put(1, 0, y, Fr(high[0][1]-need_h, L))
    ys, zs, cs = [0]*L, [0]*L, {}
    for (end, i, y), w in X.items():
        assert w >= 0
        if w == 0: continue
        o = (low, high)[end][i][0]; z = y+o if end == 0 else L-1-y+o
        assert 0 <= z < L
        ys[y] += w; zs[z] += w; cs[end, i] = cs.get((end, i), 0)+w
    assert all(v == 1 for v in ys) and all(v == 1 for v in zs)
    for end, me in ((0, low), (1, high)):
        for i, (o, c) in enumerate(me): assert cs.get((end, i), 0) == c
    return True

if __name__ == "__main__":
    rng = random.Random(5); ok = no = 0
    for _ in range(600):
        low = [(0, rng.randrange(1, 25))]+[(o, rng.randrange(0, 9)) for o in rng.sample([x for x in range(-7, 8) if x], rng.randrange(0, 5))]
        high = [(0, rng.randrange(1, 25))]+[(o, rng.randrange(0, 9)) for o in rng.sample([x for x in range(-7, 8) if x], rng.randrange(0, 5))]
        L = sum(c for _, c in low+high)
        if L < 9: continue
        r = split(L, low, high); ok += r is True; no += r is None
    print(f"(a) exact split of Theorem A: {ok} random cases with the condition, all exact in fractions; {no} without it, not tried")
    worst = 0
    for _ in range(300):                    # (b)
        n = 1000.; s, t = sorted((rng.uniform(0, n), rng.uniform(0, n)))
        for first_low in (0, 1):
            m = 4000; tags, slots = [], []
            for i in range(m):
                y = s+(t-s)*(i+.5)/m; tags += [y, y]; slots += [(s+y)/2, (t+y)/2]
            slots.sort(); tags.sort(); worst = max(worst, max(abs(a-b) for a, b in zip(slots, tags)))
            tags, slots = [], []
            for i in range(m):
                y = s+(n-s)*(i+.5)/m; tags += [y, y]; slots += [(s+y)/2, n-(y-s)/2]
            slots.sort(); worst = max(worst, max(abs(a-b) for a, b in zip(slots, tags)))
    print(f"(b) shared and lone stretches, 300 random each: sorted slots against sorted tags differ by at most {worst:.2f} (n = 1000, 8000 sample points)")
    print("(c) leaves only at the low end (path core of N, every 6th node, one_plan9.out): lower bound 2*sum(c*off)/(L+N), found, twice the average offset")
    for N, found in ((30, 15.84), (60, 30.30), (120, 58.10)):
        off = [(N+1)//2-1-v//2 for v in range(0, N, 6)]; av = sum(off)/len(off)
        print(f"    N={N:3d}: {2*av*600/(600+N):5.2f}  {found:5.2f}  {2*av:5.2f}")
