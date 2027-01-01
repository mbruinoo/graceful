# Referee A. Lemma 2 zone built as written, several big nodes in one row, exact check.
import random, sys
rng = random.Random(5); ok = 0
for it in range(3000):
    w = rng.choice([2000, 5000, 20001]); k = rng.choice([2, 3, 3, 4])
    o = rng.randrange(w, 2*w)
    h = [rng.choice([5, 5, 6, 7, 11, 20]) for _ in range(k-1)]
    x = [o]
    for a in h: x.append(x[-1]+a)
    c = [w + rng.randrange(0, 50) for _ in range(k)]
    u = sum(h)
    for attempt in range(1000):
        ts = []
        for a in h:
            L = w//50; m = L//4
            t = [-rng.randrange(m//2, m) for _ in range(2)] + [rng.randrange(m//6, m//3) for _ in range(a-3)]
            tau = rng.randrange(-3, 30)
            t.append(tau - sum(t)); rng.shuffle(t)
            if sum(1 for y in t if y <= 0) != 2 or len(set(t)) != a or max(map(abs, t)) > L: break
            ts.append((t, tau))
        if len(ts) != k-1: continue
        new = [sum(1 for y in ts[j][0] if y > 0) if j < k-1 else 0 for j in range(k)]
        for j in range(1, k): new[j] += sum(1 for y in ts[j-1][0] if y <= 0)
        length = [c[j]+new[j] for j in range(k)]
        start = [sum(length[:j]) for j in range(k)]
        holes = [[start[j+1]-y for y in ts[j][0]] for j in range(k-1)]
        hs = {y for H in holes for y in H}
        assert len(hs) == u
        sums = [y+x[j] for j in range(k) for y in range(start[j], start[j]+length[j]) if y not in hs]
        places = []; 
        for j in range(k-1):
            t, tau = ts[j]; n = h[j]; b = start[j+1]; P = []
            for r in range(n):
                y = holes[j][r]; nx = (r+1) % n
                own = j if t[nx] > 0 else j+1
                p1 = b+x[j]+r - y
                p2 = holes[j][nx]+x[own] - y
                assert p1 == x[j]+t[r]+r and p2 == x[j]+t[r]-t[nx]+(n if t[nx] <= 0 else 0)
                sums += [y+p1, y+p2]; P += [p1, p2]
            assert sum(P) == 2*n*x[j]+n*(n-1)//2+n*2+tau
            places += P
        if len(set(places)) != len(places) or set(places) & set(x): continue
        assert sorted(sums) == list(range(o, o+sum(c)+2*u)), 'sums'
        assert sum(length) == sum(c)+u and all(abs(p-o) <= 0.05*w+u for p in places)
        ok += 1; break
print('zones right', ok)
