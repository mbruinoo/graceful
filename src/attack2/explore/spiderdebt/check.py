# Independent checker from the definitions.  Input: a build as a list of brackets (parentLabel, childLabel)
# in placement order, plus k.  Checks: the brackets form the spider with k legs of length 2 (centre degree k,
# every other vertex degree <= 2, k leaves), labels are 0..2k each used once, lengths are 2k, 2k-1, ..., 1 in order
# (longest first), each bracket after the first has exactly one foot on an already-used label.
# Returns the max birth debt (= used labels strictly between the feet when the bracket is placed).
import sys, re
def check(k, br):
    m = 2 * k
    assert len(br) == m, "wrong number of brackets"
    used = set(br[0]); adj = {v: set() for v in range(m + 1)}
    labs = set(br[0])
    maxd = 0
    for i, (p, c) in enumerate(br):
        L = m - i
        assert abs(p - c) == L, f"bracket {i} has length {abs(p-c)}, expected {L}"
        assert 0 <= p <= m and 0 <= c <= m
        if i > 0:
            assert p in used and c not in used, f"bracket {i} not a growth step"
            lo, hi = min(p, c), max(p, c)
            d = sum(1 for z in used if lo < z < hi)
            maxd = max(maxd, d)
            used.add(c)
        adj[p].add(c); adj[c].add(p)
    assert used == set(range(m + 1)), "labels not all used"
    deg = sorted(len(adj[v]) for v in adj)
    # spider S(2^k): one vertex of degree k, k of degree 2, k of degree 1 (k >= 3), and a tree (m edges, connected)
    assert deg == [1] * k + [2] * k + [k], f"degree sequence {deg}"
    centre = [v for v in adj if len(adj[v]) == k][0]
    for x in adj[centre]:
        assert len(adj[x]) == 2 and all(len(adj[y]) == 1 for y in adj[x] if y != centre)
    return maxd, centre
if __name__ == "__main__":
    k = int(sys.argv[1]); s = sys.stdin.read()
    br = [(int(a), int(b)) for a, b in re.findall(r"[a-zA-Z](\d+)-(\d+)", s)]
    print("max birth debt", *check(k, br))
