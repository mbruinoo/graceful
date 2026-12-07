# Referee BP: Corollary 3S executed literally: three-arm build with u3 as the seed arm (S2R'/S2R),
# check u3 is on top, flip, graft the rest of the long leg at u3 (label 0) by alternating end insertions.
# Then move all end insertions before the (mirrored) runs and replay, to confirm "caterpillar + 2 runs".
import sys, itertools
from bp import canon, peel_ends
from build_bp import Build, flip, replay, mirror_ops, same, is_end_op
from three_bp import s2r_prime, s2r, thmD_append

def spider(beta, s1, s2, leg):
    E = []; k = 1
    for _ in range(beta): E.append((0, k)); k += 1
    for x in (s1, s2):
        u = k; E.append((0, u)); k += 1
        for _ in range(x): E.append((u, k)); k += 1
    prev = 0
    for a in leg:
        v = k; E.append((prev, v)); k += 1
        for _ in range(a): E.append((v, k)); k += 1
        prev = v
    return E

def graft(B, chain, start_name):
    """B has start_name at label 0. Hang the path v2, v3, ... (leaf counts chain) below it."""
    assert B.N[0] == start_name
    side = 'T'; prev = start_name
    for idx, a in enumerate(chain):
        if side == 'T':
            nm, _ = B.top(); assert B.ops[-1][2] == prev          # v joined to label-0 vertex = prev
            for _ in range(a): B.bottom(); assert B.ops[-1][2] == nm
            side = 'B'
        else:
            nm, _ = B.bottom(); assert B.ops[-1][2] == prev       # v joined to the top vertex = prev
            for _ in range(a): B.top(); assert B.ops[-1][2] == nm
            side = 'T'
        prev = nm

def build3s(beta, s1, s2, leg, force_rule=None):
    s3, rest = leg[0], list(leg[1:])
    rule = force_rule
    if rule is None:
        if s1 == 1 and s2 == 1: rule = 'D'
        elif s1 % 2 == 0 or s2 % 2 == 0: rule = "S2R'"
        else: rule = 'S2R'
    if rule == 'D':
        B, seed, k = thmD_append(beta, 1, 1, None)   # c at 0, arms (1, 1), nothing appended
        # whole leg grafted at c, which is at label 0
        graft(B, list(leg), 'c')
        ops = B.ops; E0, N0 = seed
        ends = [o for o in ops if is_end_op(o)]; inner = [o for o in ops if not is_end_op(o)]
        E1, N1 = replay(E0, N0, ends); assert peel_ends(E1)
        E2, N2 = replay(E1, N1, inner); assert same(E2, N2, B.E, B.N)
        return B.E, 1
    if rule == "S2R'":
        a, b = (s1, s2) if s1 % 2 == 0 else (s2, s1)
        B, seed, k = s2r_prime(beta, a, b, s3)
    else:
        a, b = (s1, s2)                               # both odd; u2 = b odd
        B, seed, k = s2r(beta, a, b, s3)
    assert B.N[-1] == 'u3', 'u3 not on top after the runs'
    Ef, Nf = flip(B.E, B.N)
    assert Nf[0] == 'u3'
    C = Build(Ef, Nf)
    graft(C, rest, 'u3')
    # reorder: flipped seed, all graft end insertions first, then the mirrored runs
    E0, N0 = flip(*seed)
    E1, N1 = replay(E0, N0, C.ops); assert peel_ends(E1)
    E2, N2 = replay(E1, N1, mirror_ops(B.ops)); assert same(E2, N2, C.E, C.N)
    return C.E, k

if __name__ == '__main__':
    cnt = 0; runs = {}
    for beta in range(1, 5):
        for s1 in range(1, 7):
            for s2 in range(1, 7):
                for L in range(1, 5):
                    for leg in itertools.product(range(1, 4), repeat=L):
                        E, k = build3s(beta, s1, s2, leg)
                        assert canon(E) == canon(spider(beta, s1, s2, leg)), (beta, s1, s2, leg)
                        assert k <= 2; runs[k] = runs.get(k, 0) + 1; cnt += 1
                        if s1 % 2 == 1 and s2 % 2 == 1:          # S2R also works when both short arms are 1
                            E, k = build3s(beta, s1, s2, leg, force_rule='S2R')
                            assert canon(E) == canon(spider(beta, s1, s2, leg))
    print(f'Corollary 3S literal: {cnt} spiders (beta 1..4, short arms 1..6, long leg 1..4 skeleton vertices '
          f'with 1..3 leaves), all built, all reorderable to caterpillar + runs; runs used: {runs}')
    print('S2R alone also covers every all-odd case, including both short arms = 1')
