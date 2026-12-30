"""Few-number formulas G = sum of weight x fact. Fitted on sibling sets so that softmax(G) is close to F_child / sum F.
python3 fit.py scratch"""
import sys, pickle, json, math
import numpy as np
from feats import NAMES

S = sys.argv[1]


def pack(path):
    sets = pickle.load(open(path, "rb"))
    X = np.array([x for s in sets for x in s["x"]])
    F = np.array([f for s in sets for f in s["F"]])
    start = np.cumsum([0] + [len(s["F"]) for s in sets])[:-1]
    own = np.repeat(np.arange(len(sets)), [len(s["F"]) for s in sets])
    tot = np.add.reduceat(F, start)
    mult = np.array([m for s in sets for m in s["mult"]], float)
    return X, F, start, own, mult * F / np.add.reduceat(mult * F, start)[own], mult


tr, te = pack(S + "/sib_train.pkl"), pack(S + "/sib_test.pkl")
mu, sd = tr[0].mean(0), tr[0].std(0) + 1e-9


def fit(cols, data=tr, iters=300):
    X, F, start, own, P, mult = data
    Z = (X[:, cols] - mu[cols]) / sd[cols]
    w = np.zeros(len(cols))
    m = v = 0
    for it in range(1, iters + 1):
        z = Z @ w
        top = np.maximum.reduceat(z, start)
        q = mult * np.exp(z - top[own])
        q /= np.add.reduceat(q, start)[own]
        g = Z.T @ (q - P) / len(start) + 1e-4 * w
        m = .9 * m + .1 * g
        v = .99 * v + .01 * g * g
        w -= .08 * (m / (1 - .9 ** it)) / (np.sqrt(v / (1 - .99 ** it)) + 1e-8)
    return w / sd[cols]


def score(w, cols, data=te):
    """share of sibling sets where the top child can be finished; mean share of F it holds, against the best child's"""
    X, F, start, own, P, mult = data
    z = X[:, cols] @ w
    end = list(start[1:]) + [len(F)]
    pick = np.array([a + np.argmax(z[a:b]) for a, b in zip(start, end)])
    return round(float((F[pick] > 0).mean()), 3), round(float(np.mean(F[pick] / np.maximum.reduceat(F, start))), 3)


if __name__ == "__main__":
    rnd = np.random.default_rng(0)
    X, F, start, own, P, mult = te
    end = list(start[1:]) + [len(F)]
    print("random child: can be finished", round(float(np.mean([(F[a:b] > 0).mean() for a, b in zip(start, end)])), 3))
    one = {NAMES[i]: score(np.array([s]), [i]) for i in range(len(NAMES)) for s in (1, -1)
           if False}
    for i, name in enumerate(NAMES):
        w = fit([i])
        print(f"  one fact: {name:20s} weight {w[0]:+.3f}", score(w, [i]))
    chosen, out = [], {}
    for step in range(5):
        best = max((i for i in range(len(NAMES)) if i not in chosen), key=lambda i: score(fit(chosen + [i], iters=200), chosen + [i], tr))
        chosen.append(best)
        w = fit(chosen)
        print("short", step + 1, [NAMES[i] for i in chosen], np.round(w, 3).tolist(), "test", score(w, chosen))
        out[f"short{step + 1}"] = dict(cols=chosen[:], w=w.tolist())
    allc = list(range(len(NAMES)))
    w = fit(allc, iters=800)
    print("all facts linear", score(w, allc))
    out["linear"] = dict(cols=allc, w=w.tolist())
    json.dump(out, open("formulas.json", "w"), indent=1)
