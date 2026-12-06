# plan6.py -- plan5 + S1' fixed + P prescribed (y = 13k/2); maximise regularity of the free parts.
import sys
import plan5
from ortools.sat.python import cp_model


def A(k):
    return {2 * j + 3: 14 * k - 2 - j for j in range(2 * k - 1)}


plan5.skfixed = A


def Pset(k):
    y = 13 * k // 2
    return set(range(4 * k)) | (set(range(6 * k, 8 * k)) - {y}) | {y + 2 * k, 10 * k - 1} | set(range(12 * k, 14 * k - 1))


def obj(m, p, f, H, k):
    P = Pset(k)
    for d in p:
        m.AddAllowedAssignments([p[d]], [[x] for x in P])
    hub_of = {H[d]: d for d in H}
    X = [h for h in range(14 * k - 1, 16 * k - 2) if h != 15 * k - 1]
    reg = []
    for h in X:
        if h + 2 in X:
            for c in (-2, 2):
                b = m.NewBoolVar(""); m.Add(f[hub_of[h + 2]] == f[hub_of[h]] + c).OnlyEnforceIf(b); reg.append(b)
    free = [d for d in p if d not in A(k)]
    for d in free:
        if d + 2 in free:
            for c in (-1, 1):
                b = m.NewBoolVar(""); m.Add(p[d + 2] == p[d] + c).OnlyEnforceIf(b); reg.append(b)
    m.Maximize(sum(reg))


if __name__ == "__main__":
    t = float(sys.argv[1])
    for k in map(int, sys.argv[2:]):
        st, free, sk = plan5.run(k, t, obj=obj)
        print(k, st)
        if free:
            print("  H2down odd hubs:", [(h, f_, l) for h, f_, l in free if h % 2])
            print("  H2down even hubs:", [(h, f_, l) for h, f_, l in free if h % 2 == 0])
            print("  Skolem odd d:", [(d, p_, r) for d, p_, r in sk if d % 2])
            print("  Skolem even d:", [(d, p_, r) for d, p_, r in sk if d % 2 == 0])
