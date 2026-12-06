import pickle, sys
from Ftypes import *
res = pickle.load(open(sys.argv[1], "rb"))
def fmt(part, basis, free, K):
    names = ["l%d" % (i+1) for i in range(K)] + ["p", "q"]
    out = []
    for i in range(K+2):
        terms = []
        if part[i] != 0: terms.append(str(part[i]))
        for b, f in zip(basis, free):
            if b[i] != 0: terms.append("%s*%s" % (b[i], names[f]))
        out.append("%s=%s" % (names[i], "+".join(terms) if terms else "0"))
    return ", ".join(out)
seen = set()
for (p, q), (tau, typ, Ty, dim) in sorted(res.items()):
    if dim >= 2 and Ty not in seen:
        seen.add(Ty)
        part, basis, free = nullspace_affine(equations(Ty), Ty[0]+3)
        print(p, q, Ty, "\n    ", fmt(part, basis, free, Ty[0]))
