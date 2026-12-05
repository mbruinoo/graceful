"""Counterexample to Prop B2 as worded: (J,B,M)=(2,2,2), K=4."""
# centre 0; mids 13,14; mid 13 -> hubs 1,2; mid 14 -> hubs 4,7
E = [(0, 13), (0, 14), (13, 1), (13, 2), (14, 4), (14, 7),
     (1, 9), (1, 3), (2, 11), (2, 5), (4, 10), (4, 8), (7, 6), (7, 12)]
m = len(E)
V = sorted({x for e in E for x in e})
assert V == list(range(m + 1))
L = {abs(a - b): (a, b) for a, b in E}
assert sorted(L) == list(range(1, m + 1))
used = set(L[m])
for l in range(m - 1, 0, -1):
    a, b = L[l]
    assert (a in used) != (b in used), l
    used |= {a, b}
low = [(a, b) for a, b in E if max(a, b) <= 8]
print("growth placement OK; edges inside [0,8]:", low, "lengths", sorted(abs(a - b) for a, b in low))
print("hubs sum", 1 + 2 + 4 + 7, "K^2 =", 16)
