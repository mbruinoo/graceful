import json, sys
from common import *
from run_even import classes

base = "/home/user/graceful/src/attack2/explore/"


def load(path):
    out = {}
    for line in open(base + path):
        r = json.loads(line)
        out.setdefault(r["J"], []).append(r)
    return out


def to_core(r):
    core = []
    for (c, leaves, d) in r["core"]:
        core.append((c[0], c[1], c[2], c[3], [(bool(s), x) for s, x in leaves], d))
    return core


def verify(path, Ms=(1, 2, 3, 4)):
    res = {}
    for J, rs in load(path).items():
        for i, r in enumerate(rs):
            core = to_core(r)
            q = len(core[0][4])
            okM = {}
            for M in Ms:
                if M < q:
                    continue
                m, edges = build_edges(J, core, M)
                okM[M] = check_tree(J, M, m, edges)
            res[(J, i)] = (q, okM)
    return res


if __name__ == "__main__":
    a4even = verify("a4even/certs_A4even.jsonl")
    a4 = verify("stems3/certs_A4.jsonl")
    print("a4even Js:", sorted(set(J for J, _ in a4even)))
    bad = {k: v for k, v in a4even.items() if any(x is not None for x in v[1].values())}
    print("a4even failing:", bad)
    print("a4even q values:", set(v[0] for v in a4even.values()), "dup J:", [k for k in a4even if k[1] > 0])
    print("stems3/certs_A4 Js:", sorted(set(J for J, _ in a4)))
    bad = {k: v for k, v in a4.items() if any(x is not None for x in v[1].values())}
    print("stems3 A4 failing (M=1..4):", bad)
    print("stems3 A4 q values:", {J: v[0] for (J, i), v in a4.items() if v[0] != 1})
    # also certs_k10
    try:
        k10 = verify("a4even/certs_k10.jsonl", Ms=(2, 3))
        print("k10 Js:", sorted(set(J for J, _ in k10)), "fail:", [k for k, v in k10.items() if any(x is not None for x in v[1].values())])
    except Exception as e:
        print("k10", repr(e))

    # ---- coverage for J in 3..81 and the case split for larger J
    cor22 = set(range(3, 23)) | {24, 26}
    certs_even = set(J for J, _ in a4even)
    print("\nJ  : sources (C22.2 / certsEven / T22.8 odd>=5 / even thms)")
    uncovered = []
    for J in range(3, 82):
        src = []
        if J in cor22: src.append("Cor22.2")
        if J in certs_even: src.append("certsA4even")
        if J % 2 == 1 and J >= 5: src.append("T22.8")
        if J % 2 == 0 and classes(J // 2): src.append("T22.13/14/15:" + ",".join(classes(J // 2)))
        if not src: uncovered.append(J)
        print(J, src)
    print("UNCOVERED in 3..81:", uncovered)
    # J in 3..81 needing stored data: not covered by an explicit theorem
    need = [J for J in range(3, 82) if not ((J % 2 == 1 and J >= 5) or (J % 2 == 0 and classes(J // 2)))]
    print("needing stored cores (no theorem applies):", need)
    print("  of which in Cor22.2:", [J for J in need if J in cor22], " only certs_even:", [J for J in need if J not in cor22 and J in certs_even], "neither:", [J for J in need if J not in cor22 and J not in certs_even])
    # printed 22.16 case split for all J up to 20000
    gaps = []
    for J in range(3, 20001):
        if J % 2 == 1:
            ok = J >= 5 or J == 3
        elif J <= 80:
            ok = (J in cor22) or (J in certs_even)
        else:
            k = J // 2
            if k % 2 == 1:
                ok = (k % 16 in (1, 9) and k >= 17) or (k % 4 == 3 and (k == 27 or k >= 35)) or \
                     (k % 16 == 13 and k >= 29) or (k % 16 == 5 and k >= 37)
            elif k % 4 == 0:
                ok = k >= 8
            else:
                ok = (k % 8 == 6 and k >= 38) or (k % 8 == 2 and k >= 58) or (k in (42, 50) and k % 12 in (6, 2))
        if not ok: gaps.append(J)
    print("22.16 printed case-split gaps J in 3..20000:", gaps)
    # also: does the 22.16 split work for even J>=70 w/o certs?
    nogap = [J for J in range(70, 20001, 2) if not classes(J // 2)]
    print("even J>=70 not covered by 22.13/14/15 as stated:", nogap)
    # density claims
    N = 24 * 16 * 3 * 5  # lcm-ish window
    import math
    L = 2 * 3 * 4 * 8 * 16 * 3  # 2304
    cov13 = [k for k in range(1000, 1000 + L) if any(c.startswith("22.13") for c in classes(k))]
    cov13_14 = [k for k in range(1000, 1000 + L) if any(c.startswith("22.13") or c.startswith("22.14") for c in classes(k))]
    left = [k for k in range(1000, 1000 + L) if not classes(k)]
    print("density 22.13: %d/%d = %.5f (13/24=%.5f); 22.13+14: %.5f (22/24=%.5f); left residues mod 12: %s" % (
        len(cov13), L, len(cov13) / L, 13 / 24, len(cov13_14) / L, 22 / 24, sorted(set(k % 12 for k in left))))
    print("odd k>=33 all covered by 13/14:", all(any(c.startswith("22.13") or c.startswith("22.14") for c in classes(k)) for k in range(33, 5000, 2)))
    print("k=10 mod 12, k>=46 covered by 22.15:", all("22.15" in classes(k) for k in range(46, 5000) if k % 12 == 10), " first k=10 mod 12 failing 22.15:", [k for k in range(10, 5000) if k % 12 == 10 and "22.15" not in classes(k)][:6])
    print("all k>=46 with k%12==10: also k=22,34 not covered:", [k for k in (22, 34) if not classes(k)])
