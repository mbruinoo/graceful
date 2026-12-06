import sys, random
from check_u import *
ks = [k for k in range(21, 10001) if in_class(k)]
print("P(k) to 10000:", len(ks), "values, failures:", [k for k in ks if check_P(k, pairing(k)) != "ok"][:5] or "none")
n = 0; bad = []
for k in [k for k in range(121, 400) if in_class(k)] + [k for k in range(1001, 1100) if in_class(k)] + [2003, 2005, 2007, 2011, 2013, 2015]:
    for M in ((2, 5) if k < 400 else (2,)):
        r = check_tree(2*k, M, *tree(k, pairing(k), M)); n += 1
        if r != "ok": bad.append((k, M, r))
print("more trees:", n, "failures:", bad or "none")
# negative control: swap two P(k) leaves at random -> tree check must fail
random.seed(1); rej = 0; tot = 0
for k in [27, 29, 35, 37, 39, 47, 21, 43]:
    for _ in range(15):
        P = pairing(k); a, b = random.sample(range(len(P)), 2)
        if P[a][1] == P[b][1]: continue
        P[a], P[b] = (P[a][0], P[b][1]), (P[b][0], P[a][1]); tot += 1
        rej += check_P(k, P) != "ok" and check_tree(2*k, 3, *tree(k, P, 3)) != "ok"
print("negative control: %d/%d rejected by both checks" % (rej, tot))
