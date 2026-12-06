# Stems of length 3: hub shifts of the stored cores (Lemma 22.17), and exact deal reach.
import json, sys, os
from reach import reach, multisets, distinct_perms
D = os.path.join(os.path.dirname(__file__), '..', 'stems3')
def cores(fname):
    last = {}
    for line in open(os.path.join(D, fname)):
        C = json.loads(line); last[(C["J"], C["q"])] = C
    return last
def shifts(C):
    J = C["J"]; s = sum(1 for path, lv, d in C["core"] for same, c in lv if same)
    T = 2*J + s                      # top: u1, u_h, same-side leaves (A = 3)
    return [path[-1] - (T - 1 - s) for path, lv, d in C["core"]]
if __name__ == "__main__":
    allc = {}
    for f in ["certs_A3.jsonl", "certs_A3q1.jsonl"]:
        allc.update(cores(f))
    for (J, q), C in sorted(allc.items()):
        if J > 12: continue
        S = shifts(C)
        print("J", J, "q", q, "shifts", sorted(S), "sum", sum(S))
    if len(sys.argv) > 1:
        J, H = int(sys.argv[1]), int(sys.argv[2])
        B = [(shifts(C), q) for (j, q), C in allc.items() if j == J]
        n = r = s = 0; dis = []
        for sz in multisets(J, 1, H):
            n += 1
            a = any(reach(S, q, sz) for S, q in B)
            b = any(min(sz) >= q and any(sum(t*(M-q) for t, M in zip(S, x)) == 0 for x in distinct_perms(sz)) for S, q in B)
            r += a; s += b
            if a != b: dis.append(sz)
        print(f"A=3 J={J} sizes 1..{H}: {n} vectors, reach {r}, sum-condition {s}, disagree {dis[:8]}")
