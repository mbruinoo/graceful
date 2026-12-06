# lift.py: turn a single-K landmark cover (landmark.py output) into a linear family
# K = K0 + D*i (each end point x = a*K/h + beta moves by a*D/h per step), then
#   (1) run bp4's symbolic certificate prove.py on it, and
#   (2) brute-force check the index problem at K0 + D*i for i = -imin..imax.
# usage: python3 lift.py lm_41_2_7.json D [imax]      -> writes fam_<name>.json
import sys, json, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "bp4"))
from prove import certify


def sets(K):
    U = [0] + list(range(4, K + 3)) + list(range(K + 4, 3 * K + 3)) + list(range(3 * K + 4, 4 * K + 3))
    Vo = [3, 4] + list(range(K + 2, 2 * K + 2)) + list(range(2 * K + 6, 3 * K + 4))
    Do = sorted(set(range(-K, K + 2)) - {1, 2 - K})
    Ve = list(range(5, K + 1)) + [2 * K + 2, 2 * K + 3, 2 * K + 4] + list(range(3 * K + 4, 4 * K + 3))
    De = sorted(set(range(-K, K + 1)) - {0, -3, K - 2})
    return U, Vo, Do, Ve, De


def slope(x, K, h, D):
    a = min(range(0, 4 * h + 3), key=lambda a: abs(h * x - a * K))
    assert (a * D) % h == 0
    return a * D // h


def lift(blocks, K, h, D):
    fam = []
    for p, s, v, n in blocks:
        a_s = slope(s, K, h, D); a_v = slope(v, K, h, D)
        a_e = slope(s + n - 1, K, h, D); a_f = slope(v + n - 1, K, h, D)
        assert a_e - a_s == a_f - a_v, (p, s, v, n)
        fam.append([p, s, v, n, a_s, a_v, a_e - a_s])
    return fam


def expand(fam, i):
    out = []
    for p, s, v, n, a_s, a_v, a_n in fam:
        s_, v_, n_ = s + i * a_s, v + i * a_v, n + i * a_n
        if n_ < 1: return None
        for j in range(n_): out.append((s_ + j, p, v_ + n_ - 1 - j))
    return out


def check(K, sol):
    U, Vo, Do, Ve, De = sets(K)
    if sorted(u for u, p, v in sol) != sorted(U): return False
    for part, V, Dl in (("o", Vo, Do), ("e", Ve, De)):
        if sorted(v for u, p, v in sol if p == part) != sorted(V): return False
        if sorted(v - u for u, p, v in sol if p == part) != sorted(Dl): return False
    return True


def brute(fam, K0, D, imin, imax):
    good = []
    for i in range(imin, imax + 1):
        sol = expand(fam, i)
        if sol is not None and check(K0 + D * i, sol): good.append(K0 + D * i)
    return good


if __name__ == "__main__":
    src = json.load(open(sys.argv[1])); D = int(sys.argv[2]); imax = int(sys.argv[3]) if len(sys.argv) > 3 else 200
    K, h = src["K"], src["h"]
    fam = lift([tuple(b) for b in src["blocks"]], K, h, D)
    # move base to the smallest K at which all lengths are >= 1
    i0 = 0
    while expand(fam, i0 - 1) is not None and K + D * (i0 - 1) > 3: i0 -= 1
    fam0 = [[p, s + i0 * a_s, v + i0 * a_v, n + i0 * a_n, a_s, a_v, a_n] for p, s, v, n, a_s, a_v, a_n in fam]
    K0 = K + D * i0
    print("base K0", K0, "blocks", len(fam0))
    print("symbolic (from K0, all i >= 0):", certify([tuple(f) for f in fam0], K0, D))
    g = brute(fam0, K0, D, 0, imax)
    print("brute force: valid at", len(g), "of", imax + 1, "values; first failures:",
          [K0 + D * i for i in range(imax + 1) if K0 + D * i not in g][:10])
    out = sys.argv[1].replace("lm_", "fam_")
    json.dump(dict(K0=K0, D=D, blocks=fam0), open(out, "w"))
    print("wrote", out)
