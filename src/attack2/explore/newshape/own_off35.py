"""Own check of topblock5: blocks at offsets 3 and 5 for every k in range, own checker, plus end-to-end graceful spider."""
import sys; sys.dont_write_bytecode = True
sys.path.insert(0, "../topblock5")
import tb5
def norm(legs):  # accept (inner, outer) pairs or 3-tuples; return (inner, outer)
    return [tuple(l[:2]) for l in legs]
def ok(m, k, legs):
    R = list(range(m+1, m+2*k+1))
    return (len(legs) == k and sorted(x for l in legs for x in l) == R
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
K = int(sys.argv[1]); bases = tb5.load()
for m in (3, 5):
    bad = []
    for k in range(2*m+1, K+1):
        L = norm(tb5.build(m, k, bases)[0])
        if not (ok(m, k, L) and graceful(m, L)): bad.append(k)
    print(f"offset {m}: every k from {2*m+1} to {K}: failures {bad[:10]}")
