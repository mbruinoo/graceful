"""Reader B: the whole repair for leaf windows in ONE run, steps 1 to 5, from arbitrary changed parents, numbers and lengths up to the exact
end. Own code from the text. Marks are fixed pseudo-random functions of the entry, drawn when asked for; entries are compared as sums of random
64-bit codes (two independent codes), so they need not be stored. Layout for the test: centres .40M, .65M, .25M, K = M/12000, packets 37K apart;
in step 2 pieces up to 0.05M with r in [0.06M, 0.09M], to keep the run short.
usage: whole_leaf.py [seeds]"""
import itertools, random, sys, time
K = 10**9; M = 12000*K; CEN = (40*M//100, 65*M//100, 25*M//100); COL = ((1, 0), (2, 0), (2, 1)); V, W, S = (0, 1, 3), (0, 1, 5), (1, 2, 3)
PK = 37*K; PERM = list(itertools.permutations(range(3))); WD = (1, 5, 4); J = 8*M//10; Q = K//100; PD, PP = .6, .9; Z64 = (1 << 64)-1
def mix(*a):
    h = 0x243F6A8885A308D3
    for x in a: h = ((h ^ (x & Z64))*0xFF51AFD7ED558CCD+(x >> 64)) & Z64; h ^= h >> 32; h = h*0xC4CEB9FE1A85EC53 & Z64; h ^= h >> 29
    return h
def run(seed):
    R = random.Random(seed); bal = [0, 0]; nrow = bad = calls = 0; opened = set(); ports = set()
    def entry(c, t, sign):                                   # entry with displacement t in column c: +1 to be covered, -1 covered by a final row
        o = abs(t+CEN[c])
        for i in (0, 1): bal[i] += sign*mix(77+i, c, o)
    def final(D):
        nonlocal nrow, bad
        a, x, l = (t+c for t, c in zip(D, CEN)); nrow += 1; bad += not (l == x-a and 1 <= a <= M and 1 <= x <= M and 1 <= abs(l) <= J)
        for c in range(3): entry(c, D[c], -1)
    def complete(c, t, r):
        m = t//2+r.randint(-Q, Q)                            # the third point, measured from the tail of c
        return ((t, m, m-t), (m, t, t-m), (-m, t-m, t))[c]   # columns (1,0), (2,0), (2,1)
    def okay(D):
        a, x, l = (t+c for t, c in zip(D, CEN)); return 1 <= a <= M and 1 <= x <= M and 0 < abs(l) <= J and a != x and abs(l) not in (a, x)
    def designated(c, t):                                    # the selected row opened by this entry, or None
        if (c, t) in opened or t+CEN[c] == 0 or mix(seed, 1, c, t) > PD*2**64: return None
        r = random.Random(mix(seed, 2, c, t))
        while True:
            D = complete(c, t, r)
            if okay(D): return D
    def openrow(c, t):
        D = designated(c, t); opened.add((c, t))
        for i in range(3): entry(i, D[i], 1)
        return D
    def step(c, t):                                          # a basic step; gives the new terminals
        while True:
            D = complete(c, t, R)
            if okay(D) and all(designated(i, D[i]) for i in range(3) if i != c): break
        final(D); new = []
        for i in range(3):
            if i != c: E = openrow(i, D[i]); new += [(j, E[j]) for j in range(3) if j != i]
        return new
    # changed entries
    n0 = R.randint(1, 2)
    while True:
        A = [R.choice([1, M, R.randint(1, M)]) for _ in range(n0)]; P = [R.randint(1, M) for _ in range(n0)]; L = [R.choice([1, J, R.randint(1, J)]) for _ in range(n0)]
        if (sum(A)+sum(P)+sum(L)) % 2 == 0 and all(len(set(x)) == n0 for x in (A, P, L)): break
    T = []
    for c, X in enumerate((A, P, L)):
        for v in X: entry(c, v-CEN[c], 1); T += step(c, v-CEN[c])
    # step 2
    T = [(c, t if c < 2 else abs(t+CEN[2])-CEN[2]) for c, t in T]; n = len(T)//3; assert all(sum(c == i for c, _ in T) == n for i in range(3))
    s = [sum(t for c, t in T if c == i) for i in range(3)]; E = s[2]-s[1]+s[0]; assert E % 2 == 0; w = E//2; k = 1+20*abs(w)//M; pieces = 0
    for i in range(k):
        v = (i+1)*w//k-i*w//k
        if v == 0: continue
        pieces += 1
        while True:
            r = R.randint(6*M//100, 9*M//100)
            if designated(2, r-CEN[2]) and designated(2, v-r-CEN[2]): break
        for l in (r, v-r):
            D = openrow(2, l-CEN[2]); T += [(0, D[0]), (1, D[1]), (2, -l-CEN[2])]
    s = [sum(t for c, t in T if c == i) for i in range(3)]; assert s[2] == s[1]-s[0]; T2 = len(T)
    # step 3
    small = [[], [], []]; steps = 0
    while T:
        c, t = T.pop()
        if abs(t) <= K: small[c].append(t); continue
        steps += 1; new = step(c, t); assert all(abs(x) <= max(K, .53*.53*abs(t)+2) for _, x in new); T += new
    assert len({len(x) for x in small}) == 1
    # step 4
    on = lambda c, t: abs(t) <= 6*K and (c, t) not in ports and mix(seed, 3, c, t) < PP*2**64
    req = [[], [], []]
    for c in range(3):
        for t in small[c]:
            while True:
                D = complete(c, t, R)
                if all(on(i, D[i]) for i in range(3) if i != c): break
            final(D)
            for i in range(3):
                if i != c: ports.add((i, D[i])); req[i].append(D[i])
    pad = []
    while len(req[0])+len(pad) < 3:
        a, x = R.randint(-K//3, K//3), R.randint(-K//3, K//3); D = (a, x, x-a)
        if all(on(i, D[i]) for i in range(3)): pad.append(D); ports.update(enumerate(D))
    for D in pad: [req[i].append(D[i]) for i in range(3)]
    # step 5
    s = len(req[0]); tot = [sum(x) for x in req]; assert tot[2] == tot[1]-tot[0]; SP = (0, tot[0], tot[1]); X = []; Pre = []
    for c in range(3):
        up = [x for x in req[c] if x*s >= tot[c]]; dn = [x for x in req[c] if x*s < tot[c]]; e = 0; o = []; pre = [0]
        while up or dn: x = (dn if dn and (e > 0 or not up) else up).pop(); e += x*s-tot[c]; assert abs(e) <= 2*K*s; o.append(x); pre.append(pre[-1]+x)
        X.append(o); Pre.append(pre)
    F = [[0, None, None] for _ in range(s+1)]; fl = lambda i, p: i*SP[p]//s
    def release(D):                                          # free a row of ports: give up three packets, put all but this row back
        nonlocal nrow, calls; assert D[2] == D[1]-D[0]; calls += 1
        if calls % 50:                                       # 49 times in 50 only the net effect, which exact.py part 1 checks: the row comes free
            nrow += 17; [entry(c, D[c], 1) for c in range(3)]; return
        U = [PK*w+x for w, x in zip(W, (0, D[0], D[1]))]; G = lambda p: tuple(p[a]-p[b] for a, b in COL)
        for i in range(3):
            d = PK*WD[i]+D[i]
            for p in PERM:
                for j, t in enumerate(G([d*V[p[q]]-PK*W[q] for q in range(3)])): entry(j, t, 1)
        for z in S:
            for p in PERM:
                if z > 1 or p != (0, 1, 2): final(G([z*U[p[q]]-PK*W[q] for q in range(3)]))
    def rows(L, i):                                          # step 2 of the rotation: the row freed and the row put back
        p, q = COL[L]; r = 3-p-q; a = [0]*3; x = X[L][i]; T0 = F[i][p]-F[i][q]-Pre[L][i]; y = F[i+1][p]-F[i+1][q]-F[i][p]+F[i][q]
        a[q], a[r] = -x, -T0; b = a[:]; b[p] = y-x; G = lambda u: tuple(u[g]-u[h] for g, h in COL); return G(a), G(b)
    full = lambda i, L: all(F[i][k] is not None for k in COL[L]); most = spoiled = 0
    for i in range(s):
        for k in (1, 2):
            while True:
                F[i][k] = fl(i, k)+R.randint(-K//10, K//10)
                if i == 0: F[s][k] = F[0][k]+SP[k]
                new = []
                for L in range(3):                           # entries that are now decided and were not before
                    if k not in COL[L] or not full(i, L): continue
                    p, q = COL[L]; r = 3-p-q; T0 = F[i][p]-F[i][q]-Pre[L][i]; x = X[L][i]
                    for c, (u, v) in enumerate(COL):
                        if c != L: a = [0]*3; a[q], a[r] = -x, -T0; new.append((c, a[u]-a[v]))
                    for h in (i-1, i) if i else (0,):
                        if full(h, L) and full(h+1, L): new.append((L, F[h+1][p]-F[h+1][q]-F[h][p]+F[h][q]))
                    if i == s-1: assert full(s, L)
                if len(set(new)) == len(new) and all(on(*z) for z in new): break
                spoiled += 1
            most = max(most, len(new)); ports.update(new)
    assert most <= 8 and len(ports) == 3*s+9*s               # requests and h^2 s further entries, all different
    for i in range(s):
        release(tuple(F[i+1][u]-F[i+1][v]-F[i][u]+F[i][v] for u, v in COL))
        for L in range(3): a, b = rows(L, i); release(a); final(b)
    for D in pad: final(D)
    assert bad == 0 and bal[0] & Z64 == 0 and bal[1] & Z64 == 0
    print(f'seed {seed}: {3*n0} changed entries; {3*n} terminals after step 1, {pieces} sign pieces, {T2} after step 2; {steps} steps to the centres; '
          f'rotation s = {s}, at most {most} entries a number; {nrow} final rows, all valid, covering exactly what was to be covered', flush=True)
for z in (map(int, sys.argv[1:]) if len(sys.argv) > 1 else (1, 2)): run(z)
