from dm import is_dm
from cons import skeleton_shift_set
tot = 0
for J in [8, 10, 12, 14, 16, 18, 20]:
    k = J // 2
    S = sorted(skeleton_shift_set(J))
    n = 0; good = []
    for mask in range(1, 1 << J):
        U = [S[i] for i in range(J) if mask >> i & 1]
        n += 1
        if sum(U) != 0: continue
        N = len(U)
        if max(U) > N - 1 or -min(U) > N - 1: continue
        if is_dm(U): good.append(tuple(U))
    expect = [(0,)] + [tuple(x for x in S if abs(x) <= 2 * a - 1) for a in range(2, k + 1)]
    print("J", J, "subsets", n, "DM subsets", len(good), "== {0} and Q_2..Q_k:", sorted(good) == sorted(expect))
    tot += n
print(tot)
