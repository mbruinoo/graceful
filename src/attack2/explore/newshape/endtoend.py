"""End-to-end check from the definition of a graceful labelling.
Spider = one leg of length m + k legs of length 2 (centre has degree k+1).
Label: centre 0; long leg zigzag 0,m,1,m-1,...; the k short legs from the explicit
top block (cpsum.solve + topblock3/frame.frame), k = 2m+1+t, 1 <= t <= m+1.
Checks: vertex labels are 0..N once, edge labels |u-v| are 1..N once (N = m+2k)."""
import sys
sys.path.insert(0, "../cpsum"); sys.path.insert(0, "../topblock3")
from cpsum import solve
from frame import frame
def graceful(m, t):
    k = 2*m + 1 + t; N = m + 2*k
    edges = []
    path = [0]; lo, hi = 1, m
    for j in range(m):
        if j % 2 == 0: path.append(hi); hi -= 1
        else: path.append(lo); lo += 1
    edges += list(zip(path, path[1:]))
    legs = frame(m, t, solve(m, t))
    assert len(legs) == k
    verts = set(path)
    for inner, outer in legs:
        edges += [(0, inner), (inner, outer)]
        verts |= {inner, outer}
    assert len(verts) == N + 1 and verts == set(range(N + 1)), (m, t)
    assert sorted(abs(u - v) for u, v in edges) == list(range(1, N + 1)), (m, t)
    return True
M = int(sys.argv[1]); cnt = 0
for m in range(1, M + 1):
    for t in range(1, m + 2):
        graceful(m, t); cnt += 1
print(f"spider (m, 2^k), k = 2m+1+t: graceful labelling verified from the definition for all m <= {M}, 1 <= t <= m+1: {cnt} trees")
m, t = 3, 2
print("example m=3, k=9:", frame(m, t, solve(m, t)))
