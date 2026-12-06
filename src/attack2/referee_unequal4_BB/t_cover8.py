from itertools import combinations_with_replacement as cwr, permutations
from dm import is_dm
from cons import *
certs = load_even_certs("../explore/a4even/certs_A4even.jsonl")
J = 8; core = certs[J]; sh = [c[3] - 16 for c in core]
w = ex = n = 0; cache = {}
for sz in cwr(range(4, 1, -1), J):
    sz = list(sz); n += 1
    if build_U7(J, sz, core) is not None: w += 1
    cov = False
    for perm in set(permutations(sz)):
        d = tuple(v - 2 for v in perm)
        if sum(x * t for x, t in zip(d, sh)) != 0: continue
        if d not in cache:
            vals = [sh[i] for i in range(J) for _ in range(d[i])]
            cache[d] = is_dm(vals)
        if cache[d]: cov = True; break
    ex += cov
print("J=8 sizes 2..4: vectors", n, "windows (U.7)", w, "Deal exact with the stored J=8 core", ex)
