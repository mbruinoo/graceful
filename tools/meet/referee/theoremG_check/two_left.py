# The two trees the exact search left undecided: find a labelling with v on 0 by swaps; check from the edges.
import random
def tree(a, b, c, d):
    P = [-1, 0, 0] + [1]*a + [2]*b
    x = len(P); P.append(1); y = len(P); P.append(1)
    P += [x]*c + [y]*d
    return P
def solve(P, seed=0):
    rng = random.Random(seed); n = len(P); E = [(i, P[i]) for i in range(1, n)]
    inc = [[] for _ in range(n)]
    for k, (u, w) in enumerate(E): inc[u].append(k); inc[w].append(k)
    while True:
        lab = [0] + rng.sample(range(1, n), n-1)
        cnt = [0]*n
        for u, w in E: cnt[abs(lab[u]-lab[w])] += 1
        miss = sum(1 for d in range(1, n) if not cnt[d])
        for it in range(200000):
            i, j = rng.sample(range(1, n), 2)
            ks = set(inc[i]) | set(inc[j])
            before = miss
            for k in ks:
                u, w = E[k]; d = abs(lab[u]-lab[w]); cnt[d] -= 1
                if not cnt[d]: miss += 1
            lab[i], lab[j] = lab[j], lab[i]
            for k in ks:
                u, w = E[k]; d = abs(lab[u]-lab[w])
                if not cnt[d]: miss -= 1
                cnt[d] += 1
            if miss == 0:
                assert sorted(lab) == list(range(n)) and lab[0] == 0
                assert sorted(abs(lab[u]-lab[w]) for u, w in E) == list(range(1, n))
                return lab
            if miss > before and rng.random() > 0.02:
                for k in ks:
                    u, w = E[k]; d = abs(lab[u]-lab[w]); cnt[d] -= 1
                    if not cnt[d]: miss += 1
                lab[i], lab[j] = lab[j], lab[i]
                for k in ks:
                    u, w = E[k]; d = abs(lab[u]-lab[w])
                    if not cnt[d]: miss -= 1
                    cnt[d] += 1
for abcd in [(7, 4, 4, 4), (9, 2, 4, 4)]:
    print(abcd, solve(tree(*abcd)), flush=True)
