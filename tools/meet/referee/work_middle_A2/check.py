# Referee M2: counts, parity, exponents and one range of MIDDLE sections 3-5 (commit 0c61524). Standard library.
import random
random.seed(1)

# 1. Counts of section 3: |X|-(m+n_L) and |Z|-(M+n_L), coins as written.
# F = free numbers = free lengths = unplaced nodes; W = waiting leaves = share lam of them.
def counts(N, lam, tau, tau1, q0):
    ns = N - 2*q0 + 1
    g = lambda x: min(x, ns//2) + min(ns-1-x, ns//2)          # x shifted into [0,ns-1]
    YR = sum(random.random() < tau*g(x)/ns for x in range(ns))
    DR = sum(random.random() < tau*2*(ns-l)/ns for l in range(1, ns//2+1))
    F = N + 1
    Y1 = sum(random.random() < tau1 for _ in range(F-YR))
    W = int(lam*F); AR = A1 = 0
    for _ in range(W):                                         # parents uniform, r'c = lam
        x = random.randrange(F) - q0
        if 0 <= x < ns and random.random() < min(1, tau*g(x)/ns/lam): AR += 1
        elif random.random() < tau1: A1 += 1
    L = W-AR-A1; m = F-W
    return (F-YR-Y1)-(m+L), (F-DR)-(m+L), (YR, DR, AR, Y1, A1)
for N in (10**5, 10**6):
    lam, tau, tau1 = 1/16, 0.05, 0.02
    dX, dZ, r = counts(N, lam, tau, tau1, int(0.003*N))
    print("N", N, "|X|-(m+n_L) =", dX, "(mean about %d)" % (-(1-lam)*tau1*N),
          "; |Z|-(M+n_L) =", dZ, "(mean about %d)" % (lam*tau1*N), "; YR DR AR Y1 A1 =", r)

# 2. Parity identity of 5.5 on random trees with random sets of unplaced leaves.
for it in range(3000):
    n = random.randint(3, 30)
    par = [None]+[random.randrange(i) for i in range(1, n)]
    deg = [0]*n
    for i in range(1, n): deg[i] += 1; deg[par[i]] += 1
    num = random.sample(range(n), n)
    out = {v for v in range(1, n) if deg[v] == 1 and random.random() < .5}
    A = sum(num[par[v]] for v in out)
    Y = sum(num[v] for v in out)          # the free numbers
    D = n*(n-1)//2 - sum(abs(num[v]-num[par[v]]) for v in range(1, n) if v not in out)
    assert (A+Y+D - sum((1+deg[v])*num[v] for v in range(n) if v not in out)) % 2 == 0
print("parity identity: 3000 random trees ok")

# 3. Step 4 after steps 2-3: choices n^(1-(k+1)c/200), k = deg q; spoiled up to n^(1-30c).
for k in (2, 100, 5998, 6000, 10000):
    e = (k+1)/200
    print("deg q", k, "choices n^(1-%.3fc) vs spoiled n^(1-30c):" % e, "enough" if e < 30 else "NOT enough")

# 4. Test (K): x+t = z, x and t both at least (1/2-0.8 eps)s (core; t = distance of y from its end).
eps = 0.01
for z in (1.0, 1.01, 1.2, 2, 24):
    lo = .5-.8*eps
    print("z/s", z, "width of x in units of s: %.4f ; if loose parents only x<0.6s: %.4f" % (z-2*lo, max(0, min(.6, z-lo)-lo)))
