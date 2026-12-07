from rec import *
import even
res = {}
# e = -1 : +3 cap on m=1 class E_{-1} blocks (T = 1 mod 3)
ok = tot = 0; keepsplit = 0
for T in range(10, 200, 3):
    B = cls(1, -1, T)
    assert is_split(B, T) and 1 + 2*len(B) == 2*T - 1
    N = lift(B, T, 3) + [(2*T+3, T+1), (2*T+5, T+2), (2*T+4, T+3)]
    tot += 1; ok += valid(1, N, len(B) + 3)
    keepsplit += len(all_splits(1, N)) > 0 and any(1 + 2*len(N) - 2*S == -1 for S in all_splits(1, N))
print("+3 cap at excess -1 (m=1):", ok, "/", tot, "valid; results having a split of excess -1:", keepsplit)
ok = tot = 0; keepsplit = 0
for n in range(15, 300, 3):
    B = even.classC(2, n)
    N = lift(B, n, 1) + [(2*n + 2, n + 1)]
    tot += 1; ok += valid(2, N, len(B) + 1)
    keepsplit += any(2 + 2*len(N) - 2*S == 0 for S in all_splits(2, N))
print("+1 loop at excess 0 (m=2):", ok, "/", tot, "valid; results having a split of excess 0:", keepsplit)
# e=1: try c with shift=c: counting says c=1-2e=-1 -> none.  Direct small exhaustive test: no 1-leg or 3-leg constant cap at e=1
for T in range(8, 60, 3):
    B = cls(1, 1, T); found = 0
    for c in (1, 2, 3, 4, 5):
        # new gap labels T+1..T+c, new top labels 2T+1+c..2T+2c+1 ; search all graphs: unique brute force of legs
        import itertools
        gap = list(range(T + 1, T + c + 1)); top = list(range(2*T + 1 + c + 1, 2*T + 1 + 2*c + 1))
        # new legs must be sum legs gap+gap=top with each gap label used twice
        for perm in itertools.permutations(gap):
            legs = [(perm[i] + gap[i], gap[i]) for i in range(c)]
            N = lift(B, T, c) + legs
            if valid(1, N, len(B) + c): found += 1
    assert found == 0
print("e=1: no constant cap of 1..5 legs of the L5 shape found for T = 8..57 (permutation search)")
