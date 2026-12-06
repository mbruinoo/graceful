from itertools import combinations_with_replacement as cwr, permutations
def dms(D):
    out = set()
    for p in permutations(range(1, D + 1)):
        out.add(tuple(sorted(p[i] - (i + 1) for i in range(D))))
    return out
for D in range(1, 9):
    real = dms(D)
    cand = set()
    for v in cwr(range(-(D - 1), D), D):
        if sum(v) != 0: continue
        s = sorted(v, reverse=True)
        if all(sum(s[:j]) <= j * (D - j) for j in range(1, D + 1)): cand.add(v)
    fails = sorted(cand - real)
    print(D, "perms-DMs", len(real), "pass necessary test", len(cand), "pass but not DM:", len(fails), fails[:3])
