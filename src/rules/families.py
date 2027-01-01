"""Big awkward trees for countone.cpp: one line "name : parents" each. python3 families.py [min max]"""
import sys

def spider(legs):
    par = []
    for L in legs:
        q = 0
        for _ in range(L):
            par.append(q)
            q = len(par)
    return par

def comb(k):                      # a path of k nodes, a leaf on each
    par = list(range(k - 1))
    return par + list(range(k))

def binary(n):
    return [(i - 1) // 2 for i in range(1, n)]

def stars(centre_leaves, arms):   # a centre with leaves, and stars of the given sizes joined to it
    par = [0] * centre_leaves
    for a in arms:
        par.append(0)
        h = len(par)
        par += [h] * a
    return par

def broom(path, leaves):
    return list(range(path - 1)) + [path - 1] * leaves

def two_busy(a, gap, b):
    par = [0] * a
    q = 0
    for _ in range(gap):
        par.append(q)
        q = len(par)
    return par + [q] * b

lo, hi = (int(sys.argv[1]), int(sys.argv[2])) if len(sys.argv) > 2 else (15, 18)
out = {}
for n in range(lo, hi + 1):
    out[f"path{n}"] = list(range(n - 1))
    for k in (3, 4, 5, 6, 7, 8):
        if (n - 1) % k == 0:
            out[f"spider_{k}legs_of_{(n-1)//k}"] = spider([(n - 1) // k] * k)
    out[f"spider_1_half_half_{n}"] = spider([1, (n - 2) // 2, n - 2 - (n - 2) // 2])
    out[f"spider_thirds_{n}"] = spider([(n - 1) // 3, (n - 1) // 3, n - 1 - 2 * ((n - 1) // 3)])
    if n % 2 == 0:
        out[f"comb{n}"] = comb(n // 2)
    out[f"binary{n}"] = binary(n)
    for k in (2, 3, 4):
        a = (n - 1 - k) // k
        left = n - 1 - k * (a + 1)
        out[f"centre{left}_plus_{k}stars{a}_{n}"] = stars(left, [a] * k)
    out[f"broom_half_{n}"] = broom(n // 2, n - n // 2)
    out[f"two_busy_gap3_{n}"] = two_busy((n - 4) // 2, 3, n - 4 - (n - 4) // 2)
for k, v in out.items():
    print(k, ":", *v)
