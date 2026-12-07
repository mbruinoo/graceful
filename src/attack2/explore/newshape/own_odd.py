"""Own check (own checker) of windowodd families G and T1, plus end-to-end graceful check with a zigzag long leg."""
import sys
sys.path.insert(0, "../windowodd"); sys.path.insert(0, "../window"); sys.path.insert(0, "../cpsum"); sys.path.insert(0, "../topblock3")
import famg, famt
def ok(m, k, legs):
    R = list(range(m+1, m+2*k+1))
    return (len(legs) == k and sorted(x for l in legs for x in l[:2]) == R
            and sorted([l[0] for l in legs] + [abs(l[0]-l[1]) for l in legs]) == R and all(abs(a-b) < a for a, b in legs))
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
for m in range(3, M+1):
    for v in range(0, m-2):
        L = famg.G_legs(m, v); assert ok(m, 4*m+3+2*v, L) and graceful(m, L), (m, v); c += 1
t = 0
for m in range(2, M+1, 2):
    L = famt.T1_legs(m); assert ok(m, 6*m-1, L) and graceful(m, L), m; t += 1
print(f"own checker: G(m,v) for 3 <= m <= {M}, 0 <= v <= m-3: {c} blocks; T1(m), even m <= {M}: {t} blocks; all valid and all give graceful spiders")
