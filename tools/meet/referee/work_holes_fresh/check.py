# Fresh reader's program for notes/proofs/holes_B.md: section 3 (b), its two examples, section 4 arithmetic.
# Run: python3 check.py   (one thread, no inputs)
import itertools

def trees(S, L):
    """All trees on the number set S (len(L)+1 numbers) using each length of L once."""
    par = {s: s for s in S}
    def find(x):
        while par[x] != x:
            x = par[x]
        return x
    edges = []
    def rec(i):
        if i == len(L):
            yield list(edges); return
        for a in S:
            b = a + L[i]
            if b in par:
                x, y = find(a), find(b)
                if x != y:
                    par[x] = y; edges.append((a, b))
                    yield from rec(i + 1)
                    edges.pop(); par[x] = x
    if len(S) == len(L) + 1:
        yield from rec(0)

def hole_sets(p, t, k, c, e):
    miss = {c + e*k*x for x in range(1, t+1)}
    S = [s for s in range(p+t+1) if s not in miss]
    L = [l for l in range(1, p+t+1) if not (l % k == 0 and l//k <= t)]
    return (S, L) if len(S) == p+1 and len(L) == p and c in S else None

def is_alpha_piece(p, t, c, e, E):
    low_top = c if e == 1 else c - t - 1
    if not all(a <= low_top < b for a, b in E):
        return False
    f = lambda x: x if x <= low_top else x - t
    num = {f(x) for ed in E for x in ed} or {0}
    return (num == set(range(p+1)) and sorted(f(b)-f(a) for a, b in E) == list(range(1, p+1))
            and f(c) in (low_top, low_top+1))

bad = tot = 0
smallest_not = {}          # t -> smallest p with a k=1 hole that is not an alpha-piece
for p in range(0, 9):
    for t in range(0, p+4):
        for e in (1, -1):
            for c in range(p+t+1):
                h = hole_sets(p, t, 1, c, e)
                if not h: continue
                for E in trees(*h):
                    if t and p <= t+1:
                        tot += 1
                        bad += not is_alpha_piece(p, t, c, e, E)
                    elif t and not is_alpha_piece(p, t, c, e, E):
                        smallest_not[t] = min(p, smallest_not.get(t, 99))
print("k=1, p<=t+1, p<=8, both directions: labellings", tot, "not alpha-piece", bad)
print("k=1 smallest p that is not an alpha-piece, by t:", dict(sorted(smallest_not.items())))

# k>=2: no hole with p < (k-1)t
low = 0
for p in range(0, 8):
    for t in range(1, 10):
        for k in range(2, 8):
            for e in (1, -1):
                for c in range(p+t+1):
                    if p < (k-1)*t and hole_sets(p, t, k, c, e): low += 1
print("k>=2 holes with p<(k-1)t:", low)

def is_tree(E):
    V = {x for ed in E for x in ed}
    seen, todo = set(), [next(iter(V))]
    while todo:
        x = todo.pop()
        if x in seen: continue
        seen.add(x)
        todo += [b for a, b in E if a == x] + [a for a, b in E if b == x]
    return len(V) == len(E)+1 and seen == V

def has_hole(E, t, k, c, e):
    p = len(E); h = hole_sets(p, t, k, c, e)
    return bool(h) and is_tree(E) and {x for ed in E for x in ed} == set(h[0]) and sorted(abs(a-b) for a, b in E) == h[1]

for t in range(1, 101):
    ds = [(0, t+1)] + [(i, 2*t+2) for i in range(t+1)]
    assert len(ds) == t+2 and has_hole(ds, t, 1, t+1, 1) and not is_alpha_piece(t+2, t, t+1, 1, ds)
    st = [(0, 2*i-1) for i in range(1, t+1)]
    assert has_hole(st, t, 2, 0, 1)
    V = {x for ed in st for x in ed}
    # not obtained from any alpha-labelling by raising the upper side by t
    assert not any(V == set(range(a+1)) | set(range(a+1+t, t+t+1)) and all(x <= a < y for x, y in st) for a in range(2*t+1))
print("double star and star, t<=100: as stated")

# section 4: smallest p allowed by lengths alone
def min_p(t1, t2):
    best = None
    for k1 in range(1, t2+3):
        for k2 in range(1, t1+3):
            A = {k1*x for x in range(1, t1+1)}; B = {k2*x for x in range(1, t2+1)}
            if not A & B:
                v = max(0, max(A | B) - t1 - t2)
                best = v if best is None else min(best, v)
    return best
assert all(min_p(a, b) == a*b - max(a, b) for a in range(1, 41) for b in range(1, 41))
print("two holes, lengths alone, t1,t2<=40: minimum equals t1t2-max")
def j_ok(j, t):
    K = range(1, t+j+3)
    best = min(max(ks)*t - j*t for ks in itertools.combinations(K, j)
               if len({k*x for k in ks for x in range(1, t+1)}) == j*t)
    return best >= t*(t-1)
assert all(j_ok(j, t) for j in (2, 3, 4) for t in range(1, 9))
print("j=2,3,4 holes, t<=8: none below t(t-1)")
