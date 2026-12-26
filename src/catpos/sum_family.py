"""Replays the hand steps of SUM_PARITY.md section 3 as arithmetic, for every n in a range (no labellings).
F: 1^(q-1) 0 1^b, b even, n = 2q+2b-1, first node on 1, last on q >= lambda(n).  C1..C3 as in onebare.cpp."""
lam = lambda n: 7 * (n // 24) - 3
bad = cnt = 0
for n in range(301, 4001, 2):
    for q in range(lam(n), (n + 1) // 2 - 1):
        b = (n + 1) // 2 - q
        if b % 2: continue
        cnt += 1
        if q >= lam(n) + 5:                       # step 1: peel 1^12 (ends on 1 and depth 1)
            ok = q - 12 >= lam(n - 24) and n - 24 >= 83
        else:                                     # step 2: x = 1^(q-2), y = 1 0 1^b, last node of y on 2, d odd
            nx, ny = 2 * q - 4, 2 * b + 3; assert nx + ny == n and nx >= 24 and ny >= 24
            ok = any(d % 2 and q - 3 - d >= lam(nx) - 1 for d in range(lam(ny), lam(ny) + 2))
        bad += not ok
print("F, n = 301..4000:", cnt, "demands,", bad, "not covered")
bad = cnt = 0
for n in range(120, 4001):                        # C1 (n = 2k) and C2 (n = 2i+1)
    k = n // 2; G = k + (n % 2)
    for q in range(lam(n) - 1, G):
        cnt += 1
        if q >= lam(n) + 13: ok = q - 14 >= lam(n - 24) - 1    # peel up to 14 places with 24 nodes
        else:                                     # y = comb with last node on 0, G_x = q; x has 2q nodes (C1) or 2q +- 1 (C2)
            ok = all(24 <= nx and 24 <= n - nx and q - 2 - (lam(nx) - 1) - (lam(n - nx) - 1) >= 1 for nx in ([2 * q] if n % 2 == 0 else [2 * q - 1, 2 * q + 1]))
        bad += not ok
print("C1, C2, n = 120..4000:", cnt, "demands,", bad, "not covered")
bad = cnt = 0
for n in range(121, 4001, 2):                     # C3: 1^b 0 1, first on 2, last on q in {lambda, lambda+1}: only these are used
    b = (n - 3) // 2
    for q in (lam(n), lam(n) + 1):
        cnt += 1; nx = 2 * q; ny = n - nx
        bad += not (nx >= 24 and ny >= 24 and q < b and q - 1 - (lam(nx) - 1) - lam(ny) >= 1)
print("C3, n = 121..4000:", cnt, "demands,", bad, "not covered")
