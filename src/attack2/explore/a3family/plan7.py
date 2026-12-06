# plan7.py -- plan5 with S1' fixed, up-leaves fixed, H3/H2-down leaves free, P free; maximise Skolem nesting.
import sys
import plan5
from plan4 import fixed


def A(k):
    return {2 * j + 3: 14 * k - 2 - j for j in range(2 * k - 1)}


plan5.skfixed = A
plan5.fixed = lambda k: fixed(k, with18=False, withH3=False)


def obj(m, p, f, H, k):
    free = [d for d in p if d not in A(k)]
    rr = []
    for d in free:
        for e in (2,):
            if d + e in free:
                for c in (-1, 1):
                    b = m.NewBoolVar(""); m.Add(p[d + e] == p[d] + c).OnlyEnforceIf(b); rr.append(b)
    m.Maximize(sum(rr))


if __name__ == "__main__":
    for k in map(int, sys.argv[2:]):
        st, free, sk = plan5.run(k, float(sys.argv[1]), obj=obj)
        print(k, st)
        if sk:
            for par in (1, 0):
                print("  ", "odd" if par else "even", [(d, p_, r) for d, p_, r in sk if d % 2 == par])
            print("  leaves", free)
