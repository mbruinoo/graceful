# show.py: print an A=3 TB core in chain form x1<x2<x3<x4 and the co-length strip.
import json, sys
def chains(C):
    out = []
    for (u1, b2, h), lv, d in C["core"]:
        lb = [v for t, v in lv if not t]; lt = [v for t, v in lv if t]
        xs = [u1, u1 + b2, b2 + h] + [h + v for v in lb]
        out.append((xs, u1, b2, h, lt, lb, d))
    return out
def strip(C):
    J = C["J"]; K = 4 * J
    lab = ["."] * (5 * J)
    for xs, *_ in chains(C):
        for k, x in enumerate(xs): lab[x] = "1234"[min(k, 3)]
    return "".join(lab[:K])
if __name__ == "__main__":
    for line in open(sys.argv[1]):
        C = json.loads(line); print("J", C["J"]); print(strip(C))
        for ch in sorted(chains(C)): print(ch)

def topstrip(C):
    J = C["J"]; T = max(v for (u1, b2, h), lv, d in C["core"] for t, v in lv if t) + 1
    T = max(T, 3 * J)
    lab = ["."] * T
    for (u1, b2, h), lv, d in C["core"]:
        lab[u1] = "u"; lab[h] = "H"
        for t, v in lv:
            if t: lab[v] = "f"
    return "".join(lab)

def botstrip(C):
    J = C["J"]; lab = ["."] * (2 * J + 1)
    for (u1, b2, h), lv, d in C["core"]:
        lab[b2] = "b"
        for t, v in lv:
            if not t: lab[v] = "l"
    return "".join(lab[1:])
