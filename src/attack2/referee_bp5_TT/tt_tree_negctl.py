# Referee TT: negative controls for tt_tree.check_tree and build.
import json, random
import tt_tree as T
random.seed(1)
B = "../explore/bp5/"
rej = tot = 0
cat = {}
for f, i in (("famC_J2_Kodd", 1), ("famD_J2_Keven", 0), ("famA_J3_Kodd", 1), ("single_J2_K3", 0), ("single_K4", 0)):
    F = json.load(open(B + f + ".json")); fam = [tuple(b) for b in F["blocks"]]
    K = F["K0"] + 2 * i; J = 4 * K + (3 if F.get("kind", "J3") == "J3" else 2)
    parts = T.bottom(J, fam, F["K0"], 2, i)
    m, edges = T.build(J, 3, parts)
    # 1. swap the labels of two random vertices (200 trials)
    for _ in range(200):
        a, b = random.sample(range(m + 1), 2)
        sw = lambda x: b if x == a else a if x == b else x
        E = [(sw(x), sw(y)) for x, y in edges]
        if set(map(frozenset, E)) == set(map(frozenset, edges)):
            continue          # automorphism (two leaves of one hub): not a perturbation
        tot += 1
        try: T.check_tree(J, 3, m, E)
        except AssertionError: rej += 1
    # 2. swap the shifts of two random pairs (100 trials): build must refuse
    for _ in range(100):
        p = list(parts); x, y = random.sample(range(1, len(p)), 2)
        if p[x][1] == p[y][1]: continue
        p[x], p[y] = (p[x][0], p[y][1]), (p[y][0], p[x][1])
        tot += 1
        try: T.build(J, 3, p)
        except AssertionError: rej += 1
    # 3. swap the w of two hubs, bypassing the BP check: tree check must refuse
    orig = T.lemmaB
    for _ in range(50):
        mp = orig(J); bs = random.sample(sorted(mp), 2)
        mp2 = dict(mp); mp2[bs[0]], mp2[bs[1]] = (mp[bs[0]][0], mp[bs[1]][1]), (mp[bs[1]][0], mp[bs[0]][1])
        T.lemmaB = lambda J_, mp2=mp2: mp2
        tot += 1
        try:
            m2, E = T.build(J, 3, parts); T.check_tree(J, 3, m2, E)
        except AssertionError: rej += 1
        T.lemmaB = orig
print("negative controls:", tot, "rejected:", rej)
