"""End-to-end graceful check (from the definition) for one leg of length m + k legs of length 2,
short legs from window families E (k = 4m+2+2u, 0 <= u <= m+1) and R3 (k = 6m+3)."""
import sys
sys.path.insert(0, "../window"); sys.path.insert(0, "../cpsum"); sys.path.insert(0, "../topblock3")
import even, r3
def graceful(m, legs):
    k = len(legs); N = m + 2*k
    path = [0]; lo, hi = 1, m
    for j in range(m):
        if j % 2 == 0: path.append(hi); hi -= 1
        else: path.append(lo); lo += 1
    edges = list(zip(path, path[1:])); verts = list(path)
    for inner, outer in legs:
        edges += [(0, inner), (inner, outer)]; verts += [inner, outer]
    return sorted(verts) == list(range(N+1)) and sorted(abs(a-b) for a, b in edges) == list(range(1, N+1))
M = int(sys.argv[1]); c = 0
for m in range(1, M+1):
    for u in range(0, m+2):
        assert graceful(m, even.E_legs(m, u)), (m, u); c += 1
    assert graceful(m, r3.R3_legs(m)), m; c += 1
print(f"graceful from the definition: all m <= {M}, k = 4m+2+2u (0 <= u <= m+1) and k = 6m+3: {c} trees")
