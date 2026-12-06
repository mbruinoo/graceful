# hookX.py -- plan5 (S1' fixed, P free) minimising the number of H2-down hubs h with f(h) != 24k - 4 - h.
import sys
import plan5


def A(k):
    return {2 * j + 3: 14 * k - 2 - j for j in range(2 * k - 1)}


plan5.skfixed = A


def obj(m, p, f, H, k):
    hub_of = {H[d]: d for d in H}
    X = [h for h in range(14 * k - 1, 16 * k - 2) if h != 15 * k - 1]
    bad = []
    for h in X:
        b = m.NewBoolVar(""); m.Add(f[hub_of[h]] == 24 * k - 4 - h).OnlyEnforceIf(b.Not()); bad.append(b)
    m.Minimize(sum(bad))


if __name__ == "__main__":
    t = float(sys.argv[1])
    for k in map(int, sys.argv[2:]):
        st, free, sk = plan5.run(k, t, obj=obj)
        print(k, st, [(h, f_) for h, f_, l in free if f_ != 24 * k - 4 - h] if free else None, flush=True)
