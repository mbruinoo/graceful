"""Check that every spiral deal printed by `spiral21 L0 L1 print` is one of the 22 types of
typetable.py, and that the L with no spiral deal are exactly the predicted failing set.
Usage: python3 check_types.py s21.txt"""
import sys
from fractions import Fraction as F
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from typetable import TYPES


def predicted_fail(L):
    return (L % 45 in (5, 14, 35, 44) and L % 7 != 1 and L % 11 not in (3, 5, 8)
            and L % 13 not in (4, 9))


T = [(tuple(map(F, P)), tuple(map(F, Q))) for P, Q in TYPES]
counts = {}
other = []
for line in open(sys.argv[1]):
    if line[0] == '#':
        p = line.split(); counts[int(p[1])] = int(p[3]); continue
    parts = line.split('|'); L, m = map(int, parts[0].split())
    b, c = map(int, parts[2].split()); a = int(parts[3])
    if not any(all(P[i] * m + Q[i] == v for i, v in enumerate((a, b, c))) for P, Q in T):
        other.append((L, a, b, c))
Ls = sorted(counts)
print("L range", Ls[0], Ls[-1])
print("spiral deals of no listed type (L>=33):", [o for o in other if o[0] >= 33][:10],
      "count", len([o for o in other if o[0] >= 33]))
zero = [L for L in Ls if counts[L] == 0]
pred = [L for L in Ls if predicted_fail(L)]
print("L with no spiral deal == predicted:", zero == pred, "; number:", len(zero))
mis = sorted(set(zero) ^ set(pred))
print("mismatches:", mis[:20])
