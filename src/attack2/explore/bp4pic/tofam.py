# tofam.py: arcs (u, part, v) of one K  ->  maximal reversal blocks  ->  linear family (lift.py),
# then the symbolic certificate and brute force.   usage: python3 tofam.py refl_81_10.json D [imax]
import sys, json
from lift import lift, brute, expand
sys.path.insert(0, "../bp4")
from prove import certify


def blocks(arcs):
    arcs = sorted(arcs); out = []; used = set()
    for u, p, v in arcs:
        if (u, p, v) in used: continue
        n = 1
        while (u + n, p, v - n) in set(arcs): n += 1
        for j in range(n): used.add((u + j, p, v - j))
        out.append((p, u, v - n + 1, n))
    return out


if __name__ == "__main__":
    R = json.load(open(sys.argv[1])); D = int(sys.argv[2]); imax = int(sys.argv[3]) if len(sys.argv) > 3 else 200
    K = R["K"]; B = blocks([tuple(a) for a in R["arcs"]])
    fam = lift(B, K, 2, D)
    i0 = 0
    while expand(fam, i0 - 1) is not None and K + D * (i0 - 1) > 3: i0 -= 1
    fam0 = [[p, s + i0 * a_s, v + i0 * a_v, n + i0 * a_n, a_s, a_v, a_n] for p, s, v, n, a_s, a_v, a_n in fam]
    K0 = K + D * i0
    print("blocks", len(fam0), "long", sum(1 for f in fam0 if f[6] > 0), "short cells", sum(f[3] for f in fam0 if f[6] == 0), "base K0", K0)
    print("symbolic (all i >= 0):", certify([tuple(f) for f in fam0], K0, D))
    g = brute(fam0, K0, D, 0, imax)
    print("brute force: valid at", len(g), "of", imax + 1, "values")
    out = sys.argv[1].replace("refl_", "famrefl_")
    json.dump(dict(K0=K0, D=D, blocks=fam0), open(out, "w")); print("wrote", out)
