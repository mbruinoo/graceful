# Referee BP: the three rules on their own, over every parameter set their own hypotheses allow
# (not only where Theorem 3A selects them), plus the d-interval claim of T3.
import sys, itertools
from bp import canon, star3
from three_bp import s2r_prime, s2r, t3, t3_ds, thmD_append, verify_runs

A = int(sys.argv[1]) if len(sys.argv) > 1 else 9
BM = int(sys.argv[2]) if len(sys.argv) > 2 else 6
n1 = n2 = n3 = n4 = 0
for beta in range(1, BM + 1):
    for s1, s2, s3 in itertools.product(range(1, A + 1), repeat=3):
        if s1 % 2 == 0:
            B, seed, k = s2r_prime(beta, s1, s2, s3); verify_runs(B, seed, k)
            assert canon(B.E) == canon(star3(beta, (s1, s2, s3))); n1 += 1
        if s2 % 2 == 1:
            B, seed, k = s2r(beta, s1, s2, s3); verify_runs(B, seed, k)
            assert canon(B.E) == canon(star3(beta, (s1, s2, s3))); n2 += 1
        for d in t3_ds(beta, s3):
            if s1 >= beta - 2 * d + 1:
                B, seed, k, _ = t3(beta, s1, s2, s3, d); verify_runs(B, seed, k)
                assert canon(B.E) == canon(star3(beta, (s1, s2, s3))); n3 += 1
        if s1 == 1 and beta % 2 == 1:
            B, seed, k = thmD_append(beta, 1, s2, s3); verify_runs(B, seed, k)
            assert canon(B.E) == canon(star3(beta, (1, s2, s3))); n4 += 1
print(f"arms 1..{A}, beta 1..{BM}: S2R' (s1 even) {n1}, S2R (s2 odd) {n2}, T3 (every valid d, s1 >= t3+1) {n3}, "
      f"ThmD+append {n4}: all valid, all right trees")

# T3 with u1 too small: what the report's wording would allow if s1 is not >= t3+1
bad = []
for beta in range(1, 7):
    for s3 in range(1, 2 * beta + 2):
        for d in t3_ds(beta, s3):
            if beta - 2 * d + 1 > 1:
                bad.append((beta, s3, d, 'needs s1 >= %d' % (beta - 2 * d + 1)))
print('T3 instances needing s1 >= t3+1 > 1 (automatic when s3 is the smallest arm):', len(bad))

# d-interval claim
for beta in range(1, 2001):
    cov = set()
    for d in range(0, beta // 2 + 1):
        t = beta - 2 * d; cov |= set(range(t + 1, d + 2 * t + 2))
    need = set(range(2, 2 * beta + 2)) | ({1} if beta % 2 == 0 else set())
    assert need <= cov, beta
    assert (1 in cov) == (beta % 2 == 0)
    assert max(cov) == 2 * beta + 1
print('d-intervals: for beta = 1..2000 they cover [2, 2beta+1], and also s3 = 1 exactly when beta is even')
# where consecutive intervals only abut (no common point)
abut = [(beta, d) for beta in range(1, 60) for d in range(0, beta // 2)
        if not (beta - 2 * d + 1 <= 2 * beta - 3 * (d + 1) + 1)]
print('consecutive intervals that only abut (beta, d):', abut[:10], '... total', len(abut))
