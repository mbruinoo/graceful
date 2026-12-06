"""Independent check from the tree definition: spider with J legs of length 5, centre label 0.
Stem (u1,b2,u3,b4,f) -> leg 0, m-u1, b2, m-u3, b4, f with m = 5J.
Checks: labels 0..m once; lengths 1..m once; every leg has 5 edges; lengths strictly
decrease along each leg away from 0 (growth placement, README Theorem 7).
Also runs stems3/coord_core.ok at M = 1.
Usage: python3 check_m1.py certs_m1.jsonl
"""
import json, sys
sys.path.insert(0, "../stems3")
import coord_core

def legs(J, stems):
    m = 5*J
    return m, [[0, m-a, b, m-c, d, e] for a, b, c, d, e in stems]

def check(J, stems):
    if len(stems) != J: return False
    m, L = legs(J, stems)
    labs = [0]+[x for leg in L for x in leg[1:]]
    if sorted(labs) != list(range(m+1)): return False
    lens = []
    for leg in L:
        if len(leg) != 6: return False
        ls = [abs(leg[k+1]-leg[k]) for k in range(5)]
        if any(ls[k+1] >= ls[k] for k in range(4)): return False
        lens += ls
    return sorted(lens) == list(range(1, m+1))

def as_core(J, stems):
    return {"J": J, "A": 4, "q": 1, "core": [[[a, b, c, d], [[True, e]], 0] for a, b, c, d, e in stems]}

if __name__ == "__main__":
    good = []; bad = []
    for line in open(sys.argv[1]):
        C = json.loads(line); J = C["J"]; S = [tuple(s) for s in C["stems"]]
        (good if check(J, S) and coord_core.ok(as_core(J, S), 1) else bad).append(J)
        # negative control: swap two leaves; must be rejected
        S2 = list(S); a, b = S2[0], S2[1]
        S2[0] = a[:4]+(b[4],); S2[1] = b[:4]+(a[4],)
        if check(J, S2): bad.append(("negctl", J))
    print("pass", sorted(set(good)), "fail", bad)
