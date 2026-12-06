# Which zero-sum multisets fail to be jump multisets, under support conditions (exhaustive, small D).
import itertools
from jump import is_jump
def supp_interval_mod0(X):
    S = set(X) | {0}
    return S == set(range(min(S), max(S)+1))
def has_pm1(X): return 1 in X and -1 in X
for D in range(2, 10):
    f1 = []; f2 = []; n1 = n2 = 0
    for ms in itertools.combinations_with_replacement(range(-(D-1), D), D):
        if sum(ms): continue
        a = supp_interval_mod0(ms); b = has_pm1(ms)
        if not (a or b): continue
        j = is_jump(ms)
        if a:
            n1 += 1
            if not j: f1.append(ms)
        if b:
            n2 += 1
            if not j: f2.append(ms)
    print(D, "interval(+0):", n1, "fails", len(f1), f1[:4], "| has +-1:", n2, "fails", len(f2), f2[:3])
