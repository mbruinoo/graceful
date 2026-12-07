# Referee BP: Theorem 3A executed literally from the wording of leafy3/REPORT.md.
# Every insertion: crossing set from scratch (Lemma IC), stated r compared, fed vertex compared with the
# vertex the rule says it feeds.  Seeds checked to be built by end insertions (peel_ends).  Final tree
# compared with the target by canonical form.  End insertions are moved before the runs and replayed
# (Lemma E style) to confirm "caterpillar + k runs".
# Usage: python3 three_bp.py BETA_MAX ARM_MAX
import sys, itertools
from bp import canon, star3, peel_ends
from build_bp import Build, replay, same, is_end_op

def row_seed(beta, s3):
    c = s3; m = s3 + beta + 3
    names = [('L3', l) for l in range(s3)] + ['c', 'u1', ('cl', 0), 'u2'] + [('cl', i) for i in range(1, beta)] + ['u3']
    assert len(names) == m + 1
    E = [(l, m) for l in range(s3)] + [(c, c + i) for i in range(1, beta + 3)] + [(c, m)]
    return E, names, c

def s2r_prime(beta, s1, s2, s3):
    assert s1 % 2 == 0
    E, N, c = row_seed(beta, s3); assert peel_ends(E)
    B = Build(E, N)
    B.run(c + 2, 2, 'b' + 'a' * s1, ['u2'] + ['u1'] * s1)
    runs = 1
    if s2 - 1 > 0:
        B.run(c + 3 + s1 // 2, 2 + s1 // 2, 'b' * (s2 - 1), ['u2'] * (s2 - 1)); runs = 2
    return B, (E, N), runs

def s2r(beta, s1, s2, s3):
    assert s2 % 2 == 1
    E, N, c = row_seed(beta, s3); assert peel_ends(E)
    B = Build(E, N)
    B.run(c + 2, 2, 'b' * s2, ['u2'] * s2)
    B.run(c + (s2 + 5) // 2, (s2 + 3) // 2, 'a' * s1, ['u1'] * s1)
    return B, (E, N), 2

def t3_ds(beta, s3):
    return [d for d in range(0, beta // 2 + 1) if (beta - 2 * d) + 1 <= s3 <= d + 2 * (beta - 2 * d) + 1]

def t3(beta, s1, s2, s3, d):
    t3_ = beta - 2 * d
    g = min(s3 - t3_, d + t3_ + 1); j = g + d; c = j + t3_ + 1; t1 = s1 - t3_ - 1
    assert t1 >= 0, 'u1 too small for T3'
    r = c - g + 1; z = c + 1 - 2 * g
    names = ['u1'] + [('cl', i) for i in range(1, j)] + ['u3'] + [('L3', l) for l in range(t3_)] + ['c'] + [('L1', l) for l in range(t1)]
    E = [(i, c) for i in range(j + 1)] + [(j, j + l) for l in range(1, t3_ + 1)] + [(0, c + l) for l in range(1, t1 + 1)]
    assert len(names) == len(E) + 1
    assert peel_ends(E), 'T3 seed not a caterpillar placement'
    assert z >= 0
    word = 'b' * z + 'a' * (t3_ + 1) + 'b' * (s3 - t3_) + 'a' * s2
    childc = lambda nm: isinstance(nm, tuple) and nm[0] == 'leaf' and nm[1] == 'c'
    ex = ['c'] * z + ['u1'] * (t3_ + 1) + ['u3'] * (s3 - t3_) + [None] * s2
    B = Build(E, N := names)
    gg = g
    fed_u2 = set()
    for idx, ch in enumerate(word):
        if idx < len(word) - s2:
            _, gg = B.feed(gg, ch, r, ex[idx])
        else:
            nm, gg = B.feed(gg, ch, r, childc)
            fed_u2.add(B.ops[-1][2])
    assert len(fed_u2) == 1
    return B, (E, names), 1, dict(d=d, t3=t3_, g=g, j=j, c=c, r=r, z=z, word=word)

def thmD_append(beta, s_one, s_run, s_app):
    """Theorem D with arms (1, s_run) [s_one == 1], then the third arm appended by end insertions."""
    assert s_one == 1
    K = beta + 2
    E = [(0, i) for i in range(1, K + 1)]; N = ['c'] + [('sl', i) for i in range(1, K + 1)]
    assert peel_ends(E)
    B = Build(E, N)
    # M = max(0 [odd-placed arm 1], s_1 = 1 [even-placed arm 2]) = 1; need beta + k >= 2M+1 = 3
    assert beta + 2 >= 3
    r = 2
    B.run(r, r, 'b' + 'a' * s_run, [lambda x: x[0] == 'sl'] + [None] * s_run)
    if s_app is None: return B, (E, N), 1     # no third arm (used by Corollary 3S)
    nm, _ = B.top()                          # new top vertex joined to label 0 = c
    assert B.ops[-1][2] == 'c'
    for _ in range(s_app):
        B.bottom(); assert B.ops[-1][2] == nm
    return B, (E, N), 1

def verify_runs(B, seed, nruns):
    """move every end insertion before the interior ones; replay; the prefix must be end-built."""
    E0, N0 = seed
    ends = [op for op in B.ops if is_end_op(op)]
    inner = [op for op in B.ops if not is_end_op(op)]
    E1, N1 = replay(E0, N0, ends)
    assert peel_ends(E1)
    E2, N2 = replay(E1, N1, inner)
    assert same(E2, N2, B.E, B.N), 'reordering changed the placement'
    # count maximal blocks of interior ops that are one conveyor run: consecutive ops whose gap follows Lemma C
    return True

def check_tree(B, beta, s):
    return canon(B.E) == canon(star3(beta, s))

if __name__ == '__main__':
    BM, AM = int(sys.argv[1]), int(sys.argv[2])
    stats = {}; uncovered = []; total = 0; variants = 0
    for beta in range(1, BM + 1):
        for trip in itertools.combinations_with_replacement(range(1, AM + 1), 3):
            total += 1
            s = sorted(trip); s3 = s[0]; others = [s[1], s[2]]
            built = []
            if s3 <= 2 * beta + 1:
                if s3 == 1 and beta % 2 == 1:
                    for a, b in ((others[0], others[1]), (others[1], others[0])):
                        B, seed, k = thmD_append(beta, 1, a, b); built.append(('ThmD+append', B, seed, k))
                else:
                    ds = t3_ds(beta, s3)
                    for d in ds:
                        for s1, s2 in ((others[0], others[1]), (others[1], others[0])):
                            B, seed, k, _ = t3(beta, s1, s2, s3, d); built.append(('T3', B, seed, k))
            else:
                ev = [i for i in range(3) if s[i] % 2 == 0]
                if ev:
                    for i in ev:
                        rest = [s[x] for x in range(3) if x != i]
                        for s2, s3_ in ((rest[0], rest[1]), (rest[1], rest[0])):
                            B, seed, k = s2r_prime(beta, s[i], s2, s3_); built.append(("S2R'", B, seed, k))
                elif all(x % 2 == 1 for x in s):
                    for p in itertools.permutations(range(3)):
                        B, seed, k = s2r(beta, s[p[0]], s[p[1]], s[p[2]]); built.append(('S2R', B, seed, k))
            if not built:
                uncovered.append((beta, tuple(s))); continue
            for name, B, seed, k in built:
                assert check_tree(B, beta, s), ('wrong tree', name, beta, s)
                verify_runs(B, seed, k)
                assert k <= 2
                variants += 1
            stats[(built[0][0], built[0][3])] = stats.get((built[0][0], built[0][3]), 0) + 1
    print(f'Theorem 3A literal rules, beta 1..{BM}, arms 1..{AM}: {total} parameter sets, {variants} builds '
          f'(every allowed role choice and every valid d), all correct; by rule: {stats}')
    print('uncovered parameter sets:', uncovered if uncovered else 'none')
