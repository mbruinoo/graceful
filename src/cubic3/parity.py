"""python3 -I parity.py MAXNODES : for every tree cap + v e with at most MAXNODES nodes, the parity property worked out from
degrees and colours agrees with the pattern v = (e b)^t e, t odd."""
import sys
sys.path.insert(0, sys.path[0] or ".")
exec(open(__file__.replace("parity.py", "check.py")).read().replace("\nmain()\n", "\n"))
def has_property(w):
    n, E, spine, col = tree("e" + w); m = n - 1; deg = [0] * n
    for a, b in E: deg[a] += 1; deg[b] += 1
    for c in (0, 1):                          # colour c all even, the other all odd
        if all(deg[v] % 2 == (col[v] != c) for v in range(n)):
            l = sum(col[v] != c for v in range(n))
            if (m * (m - 1) // 2 - l * (l - 1) // 2) % 2: return True
    return False
def pattern(w):
    v = w[:-1]
    return len(v) % 4 == 3 and all(c == "eb"[i % 2] for i, c in enumerate(v))
M = int(sys.argv[1]); count = [0, 0]
def go(v, n):
    w = v + "e"; h = has_property(w); assert h == pattern(w), w; count[h] += 1
    for c in "eabcdfghijk":
        if n + shape(c)[0] <= M: go(v + c, n + shape(c)[0])
go("", 2)
print("words", sum(count), "with the parity property", count[1], "; pattern agrees on all")
