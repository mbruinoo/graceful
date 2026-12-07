# Theorem 3A (three arms): explicit builds, every insertion checked against Lemma IC (lib.catalogue),
# final tree compared with the target.
#   one run  if min arm <= 2*beta + 1 : Theorem D + appended arm (min arm = 1) or T3 (three.py);
#   two runs otherwise                : S2R' (some arm even) or S2R (all arms odd).
# Row seed for S2R / S2R': arm u3 complete (leaves 0..s3-1, u3 on top), centre c = s3, then
# u1 = c+1, one centre leaf c+2, u2 = c+3, the other beta-1 centre leaves above.
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'leafy2'))
from lib3 import norm, catalogue, insert, canon, run_word
from genstar import tree
from three import t3_plan
from dia4conv import run as thmD

def row_seed(beta, s3):
    c = s3; m = s3 + beta + 3
    return norm([(l, m) for l in range(s3)] + [(c, c + i) for i in range(1, beta + 3)] + [(c, m)]), c

def s2r_prime(beta, s1, s2, s3):           # s1 even
    E, c = row_seed(beta, s3)
    runs = [(c + 2, 2, 'b' + 'a' * s1)]
    if s2 > 1: runs.append((c + 3 + s1 // 2, 2 + s1 // 2, 'b' * (s2 - 1)))
    return E, runs

def s2r(beta, s1, s2, s3):                 # s2 odd
    E, c = row_seed(beta, s3)
    return E, [(c + 2, 2, 'b' * s2), (c + (s2 + 5) // 2, (s2 + 3) // 2, 'a' * s1)]

def build(beta, s):
    """returns (method, number of runs, final placement)"""
    s = sorted(s)
    if s[0] <= 2 * beta + 1:
        if s[0] == 1 and beta % 2 == 1:
            ok, r, E = thmD(beta, [1, s[1]])
            E = insert(E, len(E) + 1, 0)                     # top insertion: arm vertex joined to c (label 0)
            for _ in range(s[2]): E = insert(E, 0, len(E))   # bottom insertions: leaves on the top vertex
            return 'ThmD+append', 1, E
        p = t3_plan(beta, s[2], s[1], s[0])                  # u3 = smallest arm, u1 = largest, u2 = middle
        E, _ = run_word(p['seed'], p['g'], p['r'], p['word'])
        return 'T3', 1, E
    ev = [x for x in s if x % 2 == 0]
    if ev:
        a1 = ev[0]; rest = list(s); rest.remove(a1)
        E, runs = s2r_prime(beta, a1, rest[0], rest[1]); name = "S2R'"
    else:
        a2 = s[0]; rest = list(s); rest.remove(a2)           # all odd, all >= 2beta+2 >= 3
        E, runs = s2r(beta, rest[0], a2, rest[1]); name = 'S2R'
    for g, r, w in runs: E, _ = run_word(E, g, r, w)
    return name, len(runs), E

if __name__ == '__main__':
    B, S = int(sys.argv[1]), int(sys.argv[2])
    from collections import Counter
    cnt = Counter(); bad = 0
    for beta in range(1, B + 1):
        for a in range(1, S + 1):
            for b in range(a, S + 1):
                for c in range(b, S + 1):
                    name, k, E = build(beta, (a, b, c))
                    good = canon(list(E)) == canon(tree(beta, (a, b, c)))
                    bad += not good; cnt[(name, k)] += 1
    print(f'three-arm builds, beta <= {B}, arms <= {S}: {sum(cnt.values())} trees, {bad} wrong;', dict(cnt))
    # also check the S2R / S2R' constructions on their own, for all parities they allow
    c2 = 0
    for beta in range(1, B + 1):
        for s1 in range(1, S + 1):
            for s2 in range(1, S + 1):
                for s3 in range(1, S + 1):
                    for f, okk in ((s2r_prime, s1 % 2 == 0), (s2r, s2 % 2 == 1)):
                        if not okk: continue
                        E, runs = f(beta, s1, s2, s3)
                        for g, r, w in runs: E, _ = run_word(E, g, r, w)
                        assert canon(list(E)) == canon(tree(beta, (s1, s2, s3))); c2 += 1
    print(f"S2R and S2R' on their own: {c2} parameter sets, all built the right tree")
