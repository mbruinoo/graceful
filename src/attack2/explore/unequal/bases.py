"""Base placements of S(J,2,M) from README §20 (Theorems 20.3, 20.6-20.8), as stem lists."""
import sys, os
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'allJ'))
from coord_allj import stems as fam_stems
def P(c, lo, hi, J): return [c + J * t for t in range(lo, hi + 1)]
def thm203(J, M):
    m = J * (M + 2)
    if J == 3:
        return [(m, 2, P(7, 0, M - 1, 3)), (m - 1, 4, P(5, 0, M - 1, 3)), (m - 3, 3, [1] + P(6, 0, M - 2, 3))]
    if J == 6:
        return [(m, 5, [1] + P(9, 1, M - 1, 6)), (m - 1, 7, P(7, 1, M, 6)), (m - 2, 8, P(4, 1, M, 6)),
                (m - 3, 4, P(5, 1, M, 6)), (m - 4, 9, [6] + P(8, 1, M - 1, 6)), (m - 6, 3, [2] + P(6, 1, M - 1, 6))]
    if J == 7:
        return [(m, 10, P(6, 1, M, 7)), (m - 1, 11, [12] + P(3, 2, M, 7)), (m - 2, 7, P(8, 1, M, 7)),
                (m - 3, 5, [3] + P(7, 1, M - 1, 7)), (m - 4, 2, P(2, 1, M, 7)), (m - 5, 6, [1] + P(4, 2, M, 7)),
                (m - 7, 8, [4] + P(5, 2, M, 7))]
def base(J, M):
    if J in (3, 6, 7): return thm203(J, M)
    return fam_stems(J, M)
