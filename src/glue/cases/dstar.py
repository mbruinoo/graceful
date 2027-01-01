"""python3 dstar.py M : D(a,b) = root with two neighbours that carry a and b leaves, m = a+b+2 edges.  For which k is Z_k(D(a,b)) >= 1?
One neighbour has number y = m-k (length m); try every x for the other one and every way to share out the rest."""
import sys
def ks(m):                      # {(a,b): set of k}, a >= b >= 0 ... by sharing out numbers from the largest free length down
    out = {}
    for k in range(0, m - 1):
        y = m - k
        for x in range(1, m + 1):
            if x == y or x + k > m: continue
            L = [d for d in range(m - 1, 0, -1) if d != x + k]; st = {(0, 1 << x | 1 << y)}      # (leaves at x, used numbers)
            for d in L:
                nx = set()
                for c, u in st:
                    for h, e in ((x, 1), (y, 0)):
                        for z in (h - d, h + d):
                            if 1 <= z <= m and not u >> z & 1: nx.add((c + e, u | 1 << z))
                st = nx
                if not st: break
            for c, _ in st: a, b = max(c, m - 2 - c), min(c, m - 2 - c); out.setdefault((a, b), set()).add(k)
    return out
if __name__ == "__main__":
    for m in range(3, int(sys.argv[1]) + 1):
        o = ks(m); print(m, " ".join("D(%d,%d):%s" % (a, m - 2 - a, "".join("%x" % k if k in o.get((a, m - 2 - a), ()) else "." for k in range(m - 1))) for a in range(m - 2, (m - 3) // 2, -1) if m - 2 - a >= 1 and a >= m - 2 - a))
