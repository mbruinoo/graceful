# Jump-multiset statements of REPORT §3, tested exhaustively for small sizes with own code.
from cc import *
import itertools, random
random.seed(7)

def brute(X):
    D = len(X); C = Counter(X)
    for p in itertools.permutations(range(1, D + 1)):
        if Counter(p[i] - (i + 1) for i in range(D)) == C: return True
    return False

# 0. search vs brute force
cnt = 0
for D in range(1, 8):
    for X in itertools.combinations_with_replacement(range(-(D - 1), D), D):
        if sum(X) != 0:
            continue
        a = is_jump(X); b = brute(X); cnt += 1
        assert a == b, X
        if a: assert is_perm_with_jumps(find_perm(X), X)
print('search == brute force on all sum-0 multisets, D<=7:', cnt)

# 1. {a^e,(-a)^e} jump iff a | e
cnt = 0
for a in range(1, 9):
    for e in range(1, 9):
        X = [a] * e + [-a] * e
        assert is_jump(X) == (e % a == 0), (a, e)
        cnt += 1
print('a^e criterion, a,e<=8:', cnt, 'cases ok')

# 2. comb lemma (and negative), random and exhaustive small
def rand_jump_perm(n):
    p = list(range(1, n + 1)); random.shuffle(p); return p
cnt = 0
for trial in range(3000):
    r = random.randint(1, 4)
    Ys = [rand_jump_perm(random.randint(0, 5)) for _ in range(r)]
    rho = comb(Ys)
    ws = [len(Y) + 1 for Y in Ys]; v = sum(ws)
    X = [v] + [-w for w in ws] + sum((jumps(Y) for Y in Ys), [])
    assert is_perm_with_jumps(rho, X)
    inv = [0] * len(rho)
    for i, y in enumerate(rho): inv[y - 1] = i + 1
    assert is_perm_with_jumps(inv, [-x for x in X])
    cnt += 1
print('comb lemma (+ negative): 3000 random instances ok')

# 3. rotation
for p in range(1, 15):
    for q in range(1, 15):
        assert is_perm_with_jumps(rotation(p, q), [p] * q + [-q] * p)
print('rotation p,q<=14 ok')

# 4. Lemma Z: all minimal zero-sum multisets of nonzero ints in [-R,R], size <= S
def minimal(A):
    A = list(A); n = len(A)
    # no nonempty proper zero-sum sub-multiset
    for r in range(1, n):
        for sub in itertools.combinations(range(n), r):
            if sum(A[i] for i in sub) == 0: return False
    return True
R, S = 7, 7
vals = [v for v in range(-R, R + 1) if v]
nz = 0; nmin = 0
for size in range(2, S + 1):
    for A in itertools.combinations_with_replacement(vals, size):
        if sum(A) != 0: continue
        nz += 1
        if not minimal(A): continue
        nmin += 1
        rho = lemmaZ(A)
        assert is_perm_with_jumps(rho, list(A) + [0] * (max(A) - min(A) - len(A)))
        # random greedy choices too
        for _ in range(3):
            pos = [a for a in A if a > 0]; neg = [a for a in A if a < 0]
            random.shuffle(pos); random.shuffle(neg)
            s = 0; sums = [0]
            while pos or neg:
                a = pos.pop() if s <= 0 else neg.pop()
                s += a; sums.append(s)
            pts = sums[:-1]
            assert len(set(pts)) == len(pts) and all(min(A) < x <= max(A) for x in sums)
print('Lemma Z: %d zero-sum multisets, %d minimal (values |.|<=%d, size<=%d): all ok' % (nz, nmin, R, S))

# 4b. is "minimal" needed? (non-minimal zero-sum without zeros: does A u zeros^(max-min-|A|) still work?)
fails = []
for size in range(2, 7):
    for A in itertools.combinations_with_replacement([v for v in range(-4, 5) if v], size):
        if sum(A) or minimal(A): continue
        z = max(A) - min(A) - len(A)
        if z < 0: continue
        if not is_jump(list(A) + [0] * z): fails.append(A)
print('non-minimal sets where the Lemma-Z count of zeros is not enough (|.|<=4,size<=6):', len(fails), fails[:5])

# 5. Prop 4 parts
for J in (4, 6, 8, 12):
    k = J // 2; sh = [t for t in range(-k, k + 1) if t]
    ok = any(is_jump(c) for c in itertools.combinations(sh, 3))
    print('Prop4 (2,2,2,1..) J=%d reachable?' % J, ok)
for J in (10, 14, 18, 22):
    k = J // 2; F = [t for t in range(-(k + 1), k + 1) if t not in (-k, -1)]
    ok = any(is_jump(c) for c in itertools.combinations(F, 2))
    print('Prop4 (3,3,2..) J=%d reachable?' % J, ok)
