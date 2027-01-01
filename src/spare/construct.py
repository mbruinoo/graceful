# checks of the two by-hand constructions in notes/every_length_spare.md
import random, itertools

def skip_zigzag(children, b):
    """rooted tree in which no node has two children with children; labelling with length b left out"""
    m = sum(map(len, children.values())); N = m + 1
    f = {0: 0}; lo, hi = 1, N; x = 0
    while x is not None:
        nxt = None
        for c in sorted(children.get(x, []), key=lambda c: bool(children.get(c))):   # the child with children last
            top = f[x] < lo
            if hi - lo + 1 == b:                      # length b is due: give up the far number
                if top: hi -= 1
                else: lo += 1
            if top: f[c] = hi; hi -= 1
            else: f[c] = lo; lo += 1
            if children.get(c): nxt = c
        x = nxt
    return f

def check(children, f, b):
    m = sum(map(len, children.values()))
    d = sorted(abs(f[c] - f[x]) for x, cs in children.items() for c in cs)
    assert f[0] == 0 and len(set(f.values())) == m+1 and max(f.values()) <= m+1
    assert d == [l for l in range(1, m+2) if l != b], (d, b)

rng = random.Random(1); count = 0
for t in range(3000):
    n, spine, children = 1, 0, {}
    for s in range(rng.randrange(1, 12)):
        kids = list(range(n, n + rng.randrange(1, 6))); n += len(kids)
        children[spine] = kids; spine = rng.choice(kids)
    for b in range(1, n+1): check(children, skip_zigzag(children, b), b); count += 1
print("skip zigzag:", count, "labellings of", 3000, "trees, all right")

def path_from(q, start, lo):
    """a path of q nodes on the numbers lo..lo+q-1, starting at start, lengths 1..q-1"""
    hi = lo + q - 1; seen = {start}; used = set(); out = [start]; budget = [20000]
    def go():
        if len(out) == q: return True
        budget[0] -= 1
        if budget[0] < 0: return False
        x = out[-1]
        for d in range(q-1, 0, -1):
            if d in used: continue
            for y in (x+d, x-d):
                if lo <= y <= hi and y not in seen:
                    seen.add(y); used.add(d); out.append(y)
                    if go(): return True
                    seen.remove(y); used.remove(d); out.pop()
        return False
    return out if go() else None

def two_legs(p, q, b):
    """v with legs of p and q edges, b = q or q+1: a zigzag of p edges, one edge to y, then a graceful path"""
    N = p + q + 1; l = p // 2; y = q+1 if b == q else q
    A = [0]; lo, hi = 1, N
    for i in range(p):
        if i % 2 == 0: A.append(hi); hi -= 1
        else: A.append(lo); lo += 1
    assert (lo, hi) == (l+1, l+q+1)
    for start in (l+1, l+2):
        if start <= y <= start+q-1:
            B = path_from(q, y, start)
            if B: return A, [0] + B

done = miss = 0
for p in range(0, 41):
    for q in range(1, 25):
        for b in (q, q+1):
            if p//2 > q - (b - q): continue            # the condition on the page
            r = two_legs(p, q, b)
            if r is None: miss += 1; continue
            A, B = r
            f = A + B[1:]; d = sorted(abs(x-y) for P in (A, B) for x, y in zip(P, P[1:]))
            assert len(set(f)) == len(f) == p+q+1 and max(f) <= p+q+1
            assert d == [x for x in range(1, p+q+2) if x != b], (p, q, b, d)
            done += 1
print("two legs, b = q or q+1: built", done, "of", done+miss, "(p <= 40, q <= 24)")
