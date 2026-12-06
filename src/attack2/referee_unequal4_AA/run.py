# Referee AA: build U.5 / U.6 / U.7 placements from the written constructions and check them.
import sys, random, itertools
from collections import Counter
from ref import *

def profile(sizes):
    C = Counter(sizes); vs = sorted(C, reverse=True)
    return vs, [C[v] for v in vs]

# ------------------------------------------------------------ U.5
def u5_hyp(J, sizes):
    vs, ns = profile(sizes)
    return J % 2 == 1 and J >= 5 and min(sizes) >= 2 and ns[0] % 2 == 1 and all(n % 2 == 0 for n in ns[1:])

def u5_build(J, sizes, core):
    k = (J - 1) // 2
    vs, ns = profile(sizes); r = len(vs)
    sh = shifts(core)
    rows = []; N = 0
    for j in range(r):
        N += ns[j]; a = (N - 1) // 2
        nxt = vs[j + 1] if j + 1 < r else 2
        rows += [rev(2 * a + 1)] * (vs[j] - nxt)
    row = concat(rows)
    assert is_perm_piece(row)
    return assign(row, sh)

# ------------------------------------------------------------ U.6
def u6_data(J, sizes):
    vs, ns = profile(sizes)
    odd = [v for v, n in zip(vs, ns) if n % 2]
    if J % 2 == 0 or J < 5 or min(sizes) < 2 or len(odd) != 1: return None
    c = odd[0]; rest = sorted(sizes, reverse=True); rest.remove(c)
    p = rest[0::2]; assert rest[0::2] == rest[1::2]
    k = (J - 1) // 2; p = p + [2]           # p[a-1] = p_a, p[k] = p_{k+1} = 2
    Dl = [p[a - 1] - p[a] for a in range(1, k + 1)]
    O = [a for a in range(1, k + 1) if Dl[a - 1] % 2]
    return c, p, Dl, O

def u6_ok(c, Ow, O1, O2):
    return len(Ow) <= c - 2 and 2 * abs(sum(O1) - sum(O2)) <= c - 1

def u6_build(J, sizes, core, Ow, O1, O2):
    c, p, Dl, O = u6_data(J, sizes); k = (J - 1) // 2; e0 = c - 2
    Y1, Y2 = [], []
    for a in range(1, k + 1):
        for _ in range(Dl[a - 1] // 2): Y1.append(punct(a)); Y2.append(punct(a))
    for a in O1: Y1.append(punct(a))
    for a in O2: Y2.append(punct(a))
    units = [(rev(a + 1), rev(a)) for a in Ow] + [(Zp(), [])] * (e0 - len(Ow))
    diff = sum(map(len, Y1)) - sum(map(len, Y2))
    for big, small in units:
        if diff > 0: Y1.append(small); Y2.append(big); diff -= 1
        else: Y1.append(big); Y2.append(small); diff += 1
    if diff == -1: Y1, Y2 = Y2, Y1; diff = 1
    if diff not in (0, 1): return None
    y1, y2 = concat(Y1), concat(Y2)
    assert is_perm_piece(y1) and is_perm_piece(y2)
    row = interleave(y1, y2); assert is_perm_piece(row)
    # hubs: stem j has half-shift j-k; centre size c on h = 0, pair a on +-a
    return assign(row, shifts(core))

def u6_target_ok(J, sizes):  # sizes produced by U.6 layout: c on h=0, p_a on +-a ; as a multiset this is `sizes`
    return True

def partitions(O):
    for lab in itertools.product(range(3), repeat=len(O)):
        yield [a for a, l in zip(O, lab) if l == 0], [a for a, l in zip(O, lab) if l == 1], [a for a, l in zip(O, lab) if l == 2]

def any_partition(c, O):
    """a valid (O_w,O_1,O_2) found by a deterministic search: O_w = any c-2 elements, rest balanced greedily;
    exhaustive when |O| <= 12."""
    if len(O) <= 12:
        for P in partitions(O):
            if u6_ok(c, *P): return P
        return None
    for nw in range(min(len(O), c - 2), -1, -1):
        for Ow in (O[:nw], O[len(O) - nw:]):
            rest = [a for a in O if a not in Ow]
            O1, O2 = [], []
            for a in sorted(rest, reverse=True):
                (O1 if sum(O1) <= sum(O2) else O2).append(a)
            if u6_ok(c, Ow, O1, O2): return Ow, O1, O2
    return None

# ------------------------------------------------------------ U.7
def skel_S(J):
    S = set(range(-(J - 1), J, 2)) - {-1, 3} | {0, 2}
    return S

def u7_hyp(J, sizes):
    vs, ns = profile(sizes); N = 0
    for n in ns:
        N += n
        if not (N == 1 or (N % 2 == 0 and N >= 4)): return False
    return True

def u7_build(J, sizes, core):
    vs, ns = profile(sizes); r = len(vs); sh = shifts(core)
    assert set(sh) == skel_S(J) and len(set(sh)) == J
    rows = []; N = 0
    for j in range(r):
        N += ns[j]
        R = Zp() if N == 1 else Qrow(N // 2)
        assert is_perm_piece(R) and sorted(v for v, _, _ in R) == sorted(t for t in skel_S(J) if abs(t) <= N - 1)
        nxt = vs[j + 1] if j + 1 < r else 2
        rows += [R] * (vs[j] - nxt)
    row = concat(rows)
    return assign(row, sh)

# ------------------------------------------------------------ drivers
def vectors(J, lo, hi):
    for comb in itertools.combinations_with_replacement(range(hi, lo - 1, -1), J):
        yield list(comb)

def go(stems, deal, J, sizes):
    lab, edges, m = place(stems, deal)
    return check(lab, edges, m, sizes, J)

if __name__ == '__main__':
    what = sys.argv[1]
    stat = Counter()
    if what == 'odd_exh':
        for J, lo, hi in [(5, 2, 9), (7, 2, 6), (9, 2, 5), (11, 2, 4), (13, 2, 4)]:
            core = core228(J)
            for sizes in vectors(J, lo, hi):
                if u5_hyp(J, sizes):
                    res = go(core, u5_build(J, sizes, core), J, sizes); stat['U5', J, res] += 1
                d = u6_data(J, sizes)
                if d is None: continue
                c, p, Dl, O = d
                anyok = False
                for P in partitions(O):
                    if not u6_ok(c, *P): continue
                    anyok = True
                    deal = u6_build(J, sizes, core, *P)
                    res = 'construction failed' if deal is None else go(core, deal, J, sizes)
                    stat['U6 partition', J, res] += 1
                stat['U6 vector', J, 'claimed' if anyok else 'not claimed'] += 1
                if u5_hyp(J, sizes) and not anyok: stat['U5 not inside U6', J] += 1
        for k_, v in sorted(stat.items(), key=str): print(k_, v)
    elif what == 'odd_rand':
        rnd = random.Random(int(sys.argv[2])); n = int(sys.argv[3]); Jmax = int(sys.argv[4])
        for it in range(n):
            J = rnd.randrange(5, Jmax + 1, 2); k = (J - 1) // 2
            mode = rnd.random()
            hi = rnd.choice([3, 4, 6, 10])
            if mode < 0.3:   # c = 2, all gaps odd: O = [1..k]
                p = [k + 2 - a + 1 for a in range(1, k + 1)]; c = 2
            else:
                p = sorted((rnd.randint(2, hi) for _ in range(k)), reverse=True); c = rnd.randint(2, hi)
            sizes = [c] + [x for x in p for _ in (0, 1)]
            if mode >= 0.3 and len([v for v, n_ in Counter(sizes).items() if n_ % 2]) != 1: stat['skip'] += 1; continue
            core = core228(J)
            if u5_hyp(J, sizes): stat['U5', go(core, u5_build(J, sizes, core), J, sizes)] += 1
            c, p_, Dl, O = u6_data(J, sizes)
            P = any_partition(c, O)
            if P is None: stat['U6 no partition found'] += 1; continue
            deal = u6_build(J, sizes, core, *P)
            res = 'construction failed' if deal is None else go(core, deal, J, sizes)
            stat['U6', 'c=2' if c == 2 else 'c>2', res] += 1
        for k_, v in sorted(stat.items(), key=str): print(k_, v)
    elif what == 'even_exh':
        for J, lo, hi in [(8, 2, 6), (14, 2, 4), (16, 2, 4)]:
            core, src = even_core(J)
            for sizes in vectors(J, lo, hi):
                if u7_hyp(J, sizes):
                    stat['U7', J, src, go(core, u7_build(J, sizes, core), J, sizes)] += 1
        for k_, v in sorted(stat.items(), key=str): print(k_, v)
    elif what == 'even_rand':
        rnd = random.Random(int(sys.argv[2])); n = int(sys.argv[3]); Jmax = int(sys.argv[4])
        Js = [8] + list(range(14, Jmax + 1, 2))
        for it in range(n):
            J = rnd.choice(Js)
            core, src = even_core(J)
            if core is None: stat['no core', J] += 1; continue
            # random admissible multiplicity profile
            N = 1 if rnd.random() < 0.5 else 0; ns = []
            if N: ns.append(1)
            while N < J:
                step = rnd.choice([2, 2, 4, 6]) if N >= 4 else 4 - N
                step = min(step, J - N); ns.append(step); N += step
            r = len(ns); vs = sorted(rnd.sample(range(2, 2 + r + rnd.randint(0, 6)), r), reverse=True)
            sizes = [v for v, n_ in zip(vs, ns) for _ in range(n_)]
            assert u7_hyp(J, sizes)
            stat['U7', src, go(core, u7_build(J, sizes, core), J, sizes)] += 1
        for k_, v in sorted(stat.items(), key=str): print(k_, v)
