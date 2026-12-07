# Independent referee check (BF): diamond lemma, core uniqueness, jump rule.
import itertools, random, sys
random.seed(1)

def placements(m):
    # one bracket per length d, position a in 0..m-d; keep those forming a tree on 0..m
    for pos in itertools.product(*[range(m - d + 1) for d in range(1, m + 1)]):
        E = [(a, a + d) for d, a in zip(range(1, m + 1), pos)]
        if is_tree(E, m + 1): yield frozenset(E)

def is_tree(E, n):
    p = list(range(n))
    def f(x):
        while p[x] != x: p[x] = p[p[x]]; x = p[x]
        return x
    for a, b in E:
        ra, rb = f(a), f(b)
        if ra == rb: return False
        p[ra] = rb
    return True

def deg(E, n):
    D = [0] * n
    for a, b in E: D[a] += 1; D[b] += 1
    return D

def leaf_bracket(E, v):
    return next(e for e in E if v in e)

def graceful(E, n):
    L = sorted(b - a for a, b in E)
    return L == list(range(1, n)) and is_tree(E, n)

def removable_direct(E, v):
    # definition: deleting v and closing its cell leaves a graceful tree placement
    n = len(E) + 1
    F = [(a - (a > v), b - (b > v)) for a, b in E if v not in (a, b)]
    return graceful(F, n - 1)

def remove(E, v):
    return frozenset((a - (a > v), b - (b > v)) for a, b in E if v not in (a, b))

def removable_leaves(E):
    n = len(E) + 1; D = deg(E, n)
    return [v for v in range(n) if D[v] == 1 and removable_direct(E, v)]

def defect(E, v):
    a0, b0 = leaf_bracket(E, v); r = b0 - a0
    return sum(1 for (a, b) in E if (a, b) != (a0, b0) and ((b - a > r) != (a < v < b)))

def core(E, pick):
    while len(E) > 1:
        R = removable_leaves(E)
        if not R: break
        E = remove(E, pick(R))
    return E

dia_pairs = dia_fail = order_fail = 0; tot = 0; lr_mismatch = 0
for m in range(1, 9):
    cnt = 0
    for E in placements(m):
        cnt += 1; n = m + 1; D = deg(E, n)
        # Lemma LR cross-check
        for v in range(n):
            if D[v] == 1:
                if removable_direct(E, v) != (defect(E, v) == 0): lr_mismatch += 1
        R = removable_leaves(E)
        if m >= 2:
            for u in R:
                for v in R:
                    if u == v: continue
                    dia_pairs += 1
                    Ev = remove(E, v)
                    # u's new label after closing v
                    u2 = u - (u > v)
                    ok = deg(Ev, n - 1)[u2] == 1 and removable_direct(Ev, u2)
                    v2 = v - (v > u)
                    Eu = remove(E, u)
                    ok = ok and remove(Ev, u2) == remove(Eu, v2)
                    if not ok: dia_fail += 1; print("diamond fail", m, sorted(E), u, v)
        c = [core(E, min), core(E, max), core(E, lambda R: random.choice(R)), core(E, lambda R: random.choice(R))]
        if len(set(c)) != 1: order_fail += 1; print("order fail", sorted(E))
    tot += cnt
    print("m=%d placements=%d" % (m, cnt))
print("pairs", dia_pairs, "diamond fails", dia_fail, "order fails", order_fail, "LR mismatches", lr_mismatch)

# Jump rule on stuck placements, up to 8 vertices (m <= 7)
def comps_after_cut(E, e, n):
    p = list(range(n))
    def f(x):
        while p[x] != x: x = p[x]
        return x
    for a, b in E:
        if (a, b) != e: p[f(a)] = f(b)
    return [f(x) for x in range(n)]

stuck = jumps = jfail = freed = 0; jumpstuck = 0
for m in range(2, 9):
    n = m + 1; s_m = j_m = f_m = 0
    for E in placements(m):
        if removable_leaves(E): continue
        s_m += 1; any_ok = False; D = deg(E, n)
        for v in range(n):
            if D[v] != 1 or defect(E, v) != 1: continue
            a0, b0 = leaf_bracket(E, v); r = b0 - a0
            off = [(a, b) for (a, b) in E if (a, b) != (a0, b0) and ((b - a > r) != (a < v < b))]
            assert len(off) == 1
            a, b = off[0]; d = b - a
            C = comps_after_cut(E, (a, b), n)
            for a2 in range(0, n - d):
                b2 = a2 + d
                if C[a2] == C[b2] or v in (a2, b2): continue
                over = a2 < v < b2
                if over != (d > r): continue
                F = (E - {(a, b)}) | {(a2, b2)}
                j_m += 1
                good = graceful(list(F), n) and deg(F, n)[v] == 1 and removable_direct(F, v)
                if not good: jfail += 1; print("jump fail", sorted(E), v, (a, b), (a2, b2))
                any_ok = any_ok or good
        f_m += any_ok
        print if False else None
    print("m=%d (n=%d): stuck=%d jumps=%d freed=%d" % (m, n, s_m, j_m, f_m))
    stuck += s_m; jumps += j_m; freed += f_m
print("stuck", stuck, "jumps tested", jumps, "jump failures", jfail)
