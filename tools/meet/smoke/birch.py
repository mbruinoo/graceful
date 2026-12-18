import random, time
tabu = {}
step = [0]
def cl(E, s):
    return len(E) - len({abs(s[a] - s[b]) for a, b in E})
def move(edges, slot):
    t0 = time.perf_counter(); step[0] += 1
    n = len(slot); s = list(slot)
    cnt = {}
    for a, b in edges:
        d = abs(s[a] - s[b]); cnt.setdefault(d, []).append((a, b))
    bad = set()
    for d, l in cnt.items():
        if len(l) > 1:
            for a, b in l: bad.add(a); bad.add(b)
    bad = list(bad)
    base = cl(edges, s)
    best = None; bv = 10**9
    cand = [(u, v) for u in bad for v in range(n) if v != u]
    random.shuffle(cand)
    for u, v in cand:
        if time.perf_counter() - t0 > 0.07: break
        s[u], s[v] = s[v], s[u]
        c = cl(edges, s)
        s[u], s[v] = s[v], s[u]
        key = (min(u, v), max(u, v))
        if tabu.get(key, -99) > step[0] and c >= base: continue
        c += random.random() * 0.5
        if c < bv: bv = c; best = (u, v)
    if best is None:
        best = tuple(random.sample(range(n), 2))
    tabu[(min(best), max(best))] = step[0] + 15
    return best
