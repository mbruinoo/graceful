# Referee JJ: Corollary U (jumps2/REPORT.md section 3), proof steps checked on all parameter vectors in a box,
# and small cases decided exactly by backtracking.
import itertools, sys
from collections import Counter
from jj_lib import is_jm

def thm2112_hyp(X):
    """Theorem 21.12: sum 0, negatives in {-1,-2}, positive value set = [1,M] (or the mirror)."""
    if sum(X) != 0: return False
    pos = sorted(set(v for v in X if v > 0)); neg = [v for v in X if v < 0]
    a = all(v >= -2 for v in neg) and pos == list(range(1, len(pos) + 1))
    negs = sorted(set(-v for v in X if v < 0)); posl = [v for v in X if v > 0]
    b = all(v <= 2 for v in posl) and negs == list(range(1, len(negs) + 1))
    return a or b

tested = gaps = exact = 0; first_gap = None
BOXES = [(M, m, 6) for M in range(1, 5) for m in (3, 4)] + [(M, 3, 3) for M in (5, 6)] + [(1, m, 30 if m == 3 else 4) for m in (3, 4, 5)]
for (M, m, CNT) in BOXES:
        PC = 30 if M == 1 else CNT
        for ps in itertools.product(range(1, PC + 1), repeat=M):
            for qs in itertools.product(range(1, min(CNT, 6) + 1), repeat=m):
                if sum((i + 1) * ps[i] for i in range(M)) != sum((j + 1) * qs[j] for j in range(m)): continue
                p1 = ps[0]; p2 = ps[1] if M >= 2 else 0
                A = sum((j + 1) * qs[j] for j in range(2, m))
                if not (p1 >= 2 and (p1 - 1) + 2 * (p2 - 1) >= A + 3): continue
                tested += 1
                X = [i + 1 for i in range(M) for _ in range(ps[i])] + [-(j + 1) for j in range(m) for _ in range(qs[j])]
                b = min(p2 - 1, (A + 3) // 2); a = A + 3 - 2 * b
                if not (b >= 0 and 0 <= a <= p1 - 1):
                    gaps += 1
                    if first_gap is None or len(X) < len(first_gap[0]): first_gap = (sorted(X, reverse=True), a, b)
                    # statement itself: X is covered by the mirror of Theorem 21.12 when M = 1
                    assert M == 1 and thm2112_hyp(X)
                    continue
                Z = [1] * a + [2] * b + [-1, -2] + [v for v in X if v <= -3]
                Y = list((Counter(X) - Counter(Z)).elements())
                assert sum(Z) == 0 and thm2112_hyp(Z) and all(v <= 2 for v in Z if v > 0)
                assert sum(Y) == 0 and thm2112_hyp(Y) and all(v >= -2 for v in Y if v < 0)
                if len(Y) <= 12 and len(Z) <= 12:
                    assert is_jm(Y) and is_jm(Z); exact += 1
print(f"Corollary U: {tested} vectors (boxes: M<=4, m in {3,4}, multiplicities 1..6; M=5,6, m=3, mult 1..3; M=1 with p_1<=30) satisfy the hypothesis")
print(f"  proof steps 1-3 valid (Z, Y in Thm 21.12 / mirror classes) for {tested-gaps}; Y,Z decided exactly (both <=12 elements): {exact}")
print(f"  step 1 fails (b<0) in {gaps} vectors, all with M=1; smallest: X={first_gap}")
X = first_gap[0]
print("  that X is a jump multiset (exact):", is_jm(X), "; covered directly by mirror of Thm 21.12:", thm2112_hyp(X))
