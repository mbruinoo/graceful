"""Theorem B, steps 1-3, the combinatorial claims, by brute force."""
import itertools
# step 2: no set of >= 4 old pairs in >= 2 classes has every cross-class couple exceptional
for m in range(5, 41):
    L = m - 1; links = {}
    def link(P, Q):
        if P[1]-P[0] != Q[1]-Q[0]:
            links.setdefault(P, set()).add(Q); links.setdefault(Q, set()).add(P)
    for e in range(1, L): link((0, e), (e, L))
    link((0, 1), (1, L-1)); link((1, L-1), (L-1, L))
    assert max(map(len, links.values())) <= 2
    for P in links:                      # no loop of four P-a-R-b
        for a, b in itertools.combinations(links[P], 2):
            assert not (links[a] & links[b]) - {P}, (m, P, a, b)
print("step 2: exceptional graph has degree <= 2 and no 4-loop, m = 5..40")
# steps 1 and 3: the two counts, every set of s holes
for s in range(0, 4):
    for m in range(3*s+3, 3*s+12):
        N = m + s
        for holes in itertools.combinations(range(N), s):
            A = set(range(N)) - set(holes)
            for d in range(1, s+3):
                assert sum(y+d in A for y in A) >= m-s-d
            for j in range(1, s+2):
                c = sum(y+j in A and y+j+1 in A for y in A)
                assert c >= m-2*s-j-1 >= 1
print("steps 1, 3: counts hold, s <= 3")
