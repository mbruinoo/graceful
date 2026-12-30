# case B counts only: subdivided random trees with bearers chosen to do the most damage; b <= i/20
import random, run as R
worst = [0, 1.0, 9.0]   # max (not good)/b, min good-per-colour/i, min greedy/(i/11)
random.seed(2)
for trial in range(3000):
    t = random.randrange(2, 40)
    skel = [random.randrange(c) if random.random() < .5 else max(0, c-1) for c in range(1, t)]
    mode = random.randrange(3)
    P = []; node = [0]
    for c, p in enumerate(skel, 1):
        ln = random.choice([1, 2, 3, 5, 6, 7, 30, 80]) if mode else random.choice([3, 4, 5, 6])
        prev = node[p]
        for _ in range(ln): P.append(prev); prev = len(P)
        node.append(prev)
    core = R.fromparents(P); i = len(core)
    if i < 40: continue
    leaves = {v for v in range(i) if len(core[v]) == 1}
    room = i//20 - len(leaves)
    if room < 0: continue
    extra = random.sample([v for v in range(i) if v not in leaves], room)   # also evenly spaced
    if trial % 2: extra = [v for v in range(0, i, max(1, i//max(1, room))) if v not in leaves][:room]
    H = leaves | set(extra); b = len(H); deg = [len(a) for a in core]
    X = {v for v in range(i) if v in H or deg[v] >= 3}
    good = [v for v in range(i) if v not in X and all(w not in X for w in core[v])]
    assert len(X) <= 2*b and sum(deg[v] for v in X) <= 5*b and i-len(good) <= 7*b
    col = R.colours(core)
    for c in (0, 1):
        cand = [v for v in good if col[v] == c]
        worst[1] = min(worst[1], len(cand)/i)
        assert len(cand) >= 11*i/40
        for rep in range(3):
            random.shuffle(cand); used = set(); n = 0
            for v in cand:
                nb = {v, *core[v]}
                if not nb & used: used |= nb; n += 1
            assert n >= -(-i//11); worst[2] = min(worst[2], n/(i/11))
    worst[0] = max(worst[0], (i-len(good))/b)
print("ok; max not-good/b %.2f, min good of a colour/i %.3f, min greedy/(i/11) %.2f" % tuple(worst))
