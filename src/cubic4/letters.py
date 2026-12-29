"""The 67 letters: branch types of solve4.h, their colour counts, and which can occur in a parity tree."""
import itertools, collections
BR = [(), (0,), (0,0), (1,), (2,), (0,1), (0,2), (1,1), (1,2), (2,2)]
d3 = lambda k: 1 + max(depth(x) for x in k) if k else 0
def depth(i): return 0 if not BR[i] else 1 + max(depth(x) for x in BR[i])
BR += [(x,) for x in range(3,10)] + [(x,y) for x in range(10) for y in range(x,10) if max(depth(x),depth(y)) == 2]
assert len(BR) == 66
S = "abcdfghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@$%&*"
def counts(i):                      # (nodes at odd distance from the spine node, at even distance), branch only
    o, e = 1, 0
    for k in BR[i]:
        a, b = counts(k); o += b; e += a
    return o, e
def parity(i, depth_=1):            # degree of a node at distance t from the spine node (of even colour) must be 2 or odd by colour
    # spine node with a branch has 3 edges (odd colour); distance t: odd colour iff t even
    deg = 1 + len(BR[i]); want_odd = depth_ % 2 == 0
    if (deg % 2 == 1) != want_odd or (not want_odd and deg != 2): return False
    return all(parity(k, depth_ + 1) for k in BR[i])
if __name__ == "__main__":
    cl = collections.defaultdict(list)
    for i in range(66): cl[counts(i)].append(S[i])
    print(len(cl), "colour classes besides e:", {k: "".join(v) for k, v in sorted(cl.items())})
    print("parity letters:", [S[i] for i in range(66) if parity(i)], [BR[i] for i in range(66) if parity(i)])
