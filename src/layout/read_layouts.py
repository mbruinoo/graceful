"""read_layouts.py FILE : layouts of k different stars dumped by out/pieces2 (DUMP=1): which edges are cut (marked c), where the centres stand."""
import sys
from collections import Counter
seen = set(); kind = Counter(); N = 0
for l in open(sys.argv[1]):
    w = l.split(); L = w.index("L"); e = w.index("E"); lab = [int(x) for x in w[L + 1:e]]; E = []; cut = []
    for x in w[e + 1:]:
        if "-" not in x: break
        a, b = x.rstrip("c").split("-"); E.append((int(a), int(b)));
        if x.endswith("c"): cut.append(E[-1])
    if (tuple(lab), tuple(cut)) in seen: continue
    seen.add((tuple(lab), tuple(cut))); N += 1; d = Counter(z for q in E for z in q); C = [b if a == 0 else a for a, b in E if 0 in (a, b)]
    at_r = [("C%d" % (d[a or b] - 1), abs(lab[a] - lab[b])) for a, b in cut if 0 in (a, b)]; lf = [("leaf of C%d" % (d[[z for z in q if d[z] > 1][0]] - 1), abs(lab[q[0]] - lab[q[1]])) for q in cut if 0 not in q]
    kind[(len(C), len(at_r), len(lf))] += 1
    print("k", len(C), "r on", lab[0], "of", len(lab), "| centres", ["C%d:%d" % (d[x] - 1, lab[x]) for x in C], "| cut at r", at_r, "| cut leaves", lf)
print("(k, cuts at r, cut leaves):", sorted(kind.items()))
