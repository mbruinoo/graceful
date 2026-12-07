# Check: every vertex printed by `onestep rot N` is the far end of a pendant path (length L >= 0)
# hanging at the middle of a double hub DH(p,q), and (p,q) fails the arithmetic rule H2
# (src/attack/anchors/PROOFS.txt; Van Bussel 2004).  Reads `onestep rot N` output on stdin.
import sys, re, networkx as nx
def h2_anchor(p, q):
    m = p + q + 2
    for x in (p, q):
        for s in range(2, m + 1):
            if m % s: continue
            t = m // s; j = x - (s - 2)
            if 0 <= j <= t - 1 and (t % 2 == 0 or j % 2 == 0): return True
    return False
m = None; ok = 0; bad = 0; seen = {}
for line in sys.stdin:
    h = re.match(r"m=(\d+)", line)
    if h: m = int(h.group(1)); continue
    if "bad vertices" not in line: continue
    es = re.findall(r"(\d+)-(\d+)", line.split("bad vertices")[0])
    for v in [int(x) for x in line.split(":")[-1].split()]:
        T = nx.Graph(); T.add_edges_from((int(a), int(b)) for a, b in es)
        L = 0
        while T.degree(v) == 1:
            w = next(iter(T.neighbors(v))); T.remove_node(v); v = w; L += 1
        good = False
        if T.degree(v) == 2:
            a, b = T.neighbors(v)
            if all(T.degree(u) == 1 for c in (a, b) for u in T.neighbors(c) if u != v):
                p, q = T.degree(a) - 1, T.degree(b) - 1
                good = not h2_anchor(p, q)
                seen.setdefault(m, set()).add((max(p, q), min(p, q), L))
        ok += good; bad += (not good)
print("of the right form:", ok, " not:", bad)
for k in sorted(seen): print(k, sorted(seen[k]))
# predicted list
for n in range(4, 13):
    pred = sorted((p, q, n - p - q - 3) for p in range(0, n) for q in range(0, p + 1) if n - p - q - 3 >= 0 and not h2_anchor(p, q))
    print("predicted n=%d" % n, pred)
