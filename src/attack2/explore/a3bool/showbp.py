# showbp: print a hook core as its bottom-puzzle solution in A2 coordinates:
# hub h' (A3 hub - J + 1), w = J-1-u1, b = b2, leaves; sums b-w, b+h', l+h'.
import json, sys
C = json.load(open(sys.argv[1])); J = C["J"]
print("J", J)
for (u, b, h), lv, d in sorted(C["core"], key=lambda c: c[0][2]):
    hp = h - J + 1; w = J - 1 - u; L = [v for t, v in lv if not t]
    print("h'=%3d w=%3d b=%3d L=%-10s  b-w=%3d  b+h'=%3d  l+h'=%s" % (hp, w, b, L, b - w, b + hp, [l + hp for l in L]))
