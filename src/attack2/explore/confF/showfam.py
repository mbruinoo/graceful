import sys
from famlib import *
def fmt(T, s):
    part, basis, free = s; K = T[0]
    names = ["l%d" % (i+1) for i in range(K)] + ["p", "q"]
    out = []
    for i in range(K):
        terms = []
        for b, f in zip(basis, free):
            if b[i] != 0: terms.append("%s%s" % ("" if b[i] == 1 else ("-" if b[i] == -1 else str(b[i])+"*"), names[f]))
        if part[i] != 0 or not terms: terms.append(str(part[i]))
        out.append("%s=%s" % (names[i], " + ".join(terms)))
    return ", ".join(out)
if __name__ == "__main__":
    kn = {0: "D+", 1: "D-", 2: "A"}
    for f in sys.argv[1:]:
        for l in open(f):
            T = parse(l); s = solve_type(T)
            print(T[1], [kn[k] for k in T[2]], "odd", T[3], "even", T[4], "::", fmt(T, s))
