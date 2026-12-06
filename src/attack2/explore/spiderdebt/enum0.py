# Enumerate builds of the spider S(2^k) with centre at label 0 and a prescribed mid set M,
# max birth debt <= D. Prints each as tip:length:mid triples.  Usage: python3 enum0.py k D limit
import sys
k, D, lim = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
m = 2 * k; D3 = k // 3
# pattern guess (k = 3D): tips 1..2D and 3D+1,3D+3,..,5D-1 ; mids the rest
T = set(range(1, 2 * D3 + 1)) | set(range(3 * D3 + 1, 5 * D3, 2))
M = set(range(1, m + 1)) - T
assert len(M) == k and m in M
used = [False] * (m + 1); used[0] = True
openm = set(); out = []; cnt = 0
def debt(a, b):
    a, b = min(a, b), max(a, b)
    return sum(used[a + 1:b])
def rec(L, trip):
    global cnt
    if cnt >= lim: return
    if L == 0:
        cnt += 1; print(sorted(trip)); return
    if L in M:
        if debt(0, L) > D: return
        used[L] = True; openm.add(L)
        rec(L - 1, trip)
        used[L] = False; openm.discard(L); return
    for x in sorted(openm):
        for y in (x - L, x + L):
            if 0 < y <= m and y in T and not used[y] and debt(x, y) <= D:
                used[y] = True; openm.discard(x)
                rec(L - 1, trip + [(y, L, x)])
                used[y] = False; openm.add(x)
rec(m, [])
print("count", cnt)
