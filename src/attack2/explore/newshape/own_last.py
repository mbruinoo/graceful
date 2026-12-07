"""Own check: families Q (k = 6m+1, m >= 1) and P (k = 6m-1, m >= 3), typed from the written tables in
windowlast/REPORT.md; checked as top blocks and as graceful spiders (zigzag long leg of length m)."""
import sys
R = lambda a, b: range(a, b+1)
def Q(m):
    L = [(2*x+7*m+3, x) for x in R(m+1, 2*m)] + [(2*x+5*m+2, x) for x in R(2*m+1, 3*m+1)]
    L += [(2*x-m, x) for x in R(3*m+2, 4*m)] + [(2*x-3*m+1, x) for x in R(4*m+1, 5*m)]
    L += [(2*y-3*m-1, y) for y in R(7*m+3, 8*m+1)] + [(5*m+1, 8*m+2), (7*m+2, 8*m+3)]
    L += [(2*y-5*m-2, y) for y in R(8*m+4, 9*m+2)] + [(5*m+2, 9*m+3)]
    return L
def P(m):
    L = [(2*x+7*m+2, x) for x in R(m+1, 2*m)] + [(2*x+5*m+1, x) for x in R(2*m+1, 3*m+1)]
    L += [(2*x-m, x) for x in R(3*m+2, 4*m)] + [(2*x-3*m+1, x) for x in R(4*m+1, 5*m-2)]
    L += [(5*m+2, 7*m+2)] + [(2*y-3*m-1, y) for y in R(7*m+3, 8*m-1)] + [(7*m-1, 8*m), (5*m, 8*m+1)]
    L += [(2*y-5*m, y) for y in R(8*m+2, 9*m-1)] + [(5*m-1, 9*m), (5*m+1, 9*m+1), (7*m+1, 9*m+2)]
    return L
def ok(m, k, legs):
    Rg = list(range(m+1, m+2*k+1))
    return (len(legs) == k and sorted(x for l in legs for x in l) == Rg
            and sorted([l[0] for l in legs] + [abs(l[0]-l[1]) for l in legs]) == Rg and all(abs(a-b) < a for a, b in legs))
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
M = int(sys.argv[1])
bq = [m for m in range(1, M+1) if not (ok(m, 6*m+1, Q(m)) and graceful(m, Q(m)))]
bp = [m for m in range(3, M+1) if not (ok(m, 6*m-1, P(m)) and graceful(m, P(m)))]
print(f"Q(m), m = 1..{M}: failures {bq}; P(m), m = 3..{M}: failures {bp}")
