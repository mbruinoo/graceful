# family.py: expand a linear block family (stretch.py output) at K = K0 + i*D, check the index problem,
# build the full BP_J solution (frame + dominoes + Q) and the A = 3 core, verify.
import sys, json
from idx import sets
from mkcore import verify


def expand(fam, i):
    out = []
    for part, s, v, n, a_s, a_v, a_n in fam:
        s_, v_, n_ = s + i * a_s, v + i * a_v, n + i * a_n
        for j in range(n_): out.append((s_ + j, part, v_ + n_ - 1 - j))
    return out


def check_idx(K, sol):
    U, Vo, Do, Ve, De = sets(K)
    if sorted(u for u, p, v in sol) != sorted(U): return "U"
    for part, V, D in (("o", Vo, Do), ("e", Ve, De)):
        if sorted(v for u, p, v in sol if p == part) != sorted(V): return "V" + part
        if sorted(v - u for u, p, v in sol if p == part) != sorted(D): return "D" + part
    return True


def full(K, sol, kind="J3"):
    k = 2 * K + 1
    if kind == "J3":
        J = 2 * k + 1; Q = 3 * k + 4
        prs = [(6, 8, -6), (7, k + 7, k - 5), (k + 6, Q + 1, -(k - 4))]
    else:                                   # bp5 frame E, J = 2k
        J = 2 * k; Q = 4 * k - 5
        prs = [(6, 8, -6), (7, k + 5, k - 3), (k + 4, 4 * k - 4, -(k - 2))]
    for u, p, v in sol:
        b = 2 * u + 1; y = 2 * v if p == "o" else 2 * v + 1
        prs.append((b, b + 1, y - b))
    return J, prs, Q


if __name__ == "__main__":
    D = json.load(open(sys.argv[1])); kind = D.get("kind", "J3"); __import__("os").environ["BP5KIND"] = kind; fam = [tuple(f) for f in D["blocks"]]
    imax = int(sys.argv[2]); Ms = range(2, int(sys.argv[3]) + 1) if len(sys.argv) > 3 else range(2, 4)
    bad = []
    for i in range(imax + 1):
        K = D["K0"] + i * D["D"]
        sol = expand(fam, i)
        r = check_idx(K, sol)
        if r is not True: bad.append((K, r)); print(K, "idx fail", r, flush=True); continue
        J, prs, Q = full(K, sol, kind)
        ok, C = verify(J, prs, Q, Ms)
        print(K, "J", J, "core", ok if ok is not True else "verified", flush=True)
        if ok is not True: bad.append((K, C))
    print("bad", bad)
