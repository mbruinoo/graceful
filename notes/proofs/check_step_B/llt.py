"""5. Local limit (section 8) at sizes where the exact law fits: P(Y=t) against k^2 (2 pi)^(-r/2) det(Gamma)^(-1/2) at points near the tilted mean."""
from common import *
import sys, numpy as np
rng = random.Random(4); ok = True
def say(name, good):
    global ok; ok &= good; print(("pass  " if good else "FAIL  ")+name)
def basis(k):
    B = []
    for bl in (0, 1):
        for j in range(1, k):
            v = np.zeros(2*k); v[bl*k:bl*k+j] = 1; v[bl*k+j] = -j; B.append(v/np.linalg.norm(v))
    return np.array(B)
ctl = []; zero = 0
for k, d, reps in ((2, 1, (20, 80, 320)), (2, 2, (10, 40, 160)), (3, 1, (4, 8, 16)), (3, 2, (1, 2, 4))):
    Z = patterns(k, d); B = basis(k); r = 2*k-2
    lam = B.T @ np.array([rng.gauss(0, 1) for _ in range(r)]); lam *= .1/math.sqrt(5)/np.linalg.norm(lam)
    line = []; H = hermite(gens(k, d))
    for rep in reps:
        # law on an array over the free coordinates (last one of each block dropped)
        free = [i for i in range(2*k) if i not in (k-1, 2*k-1)]; q = rep*len(Z)
        shape = [q+1 if i < k else d*q+1 for i in free]; law = np.zeros(shape); law[(0,)*r] = 1.0; done = 0
        mean = np.zeros(2*k); cov = np.zeros((2*k, 2*k)); base = [0]*(2*k)
        for z in Z:
            vs = [vec(k, z, y) for y in range(k)]; p = np.array([math.exp(lam @ np.array(v)) for v in vs]); p /= p.sum()
            A = np.array(vs, float); mu = p @ A; mean += rep*mu; cov += rep*((A-mu).T @ (p[:, None]*(A-mu)))
            base = [b+rep*c for b, c in zip(base, vs[0])]
            for _ in range(rep):
                new = np.zeros(shape); dim = [done+1 if i < k else d*done+1 for i in free]
                src = law[tuple(slice(0, s) for s in dim)]
                for v, w in zip(vs, p): new[tuple(slice(v[i], v[i]+s) for i, s in zip(free, dim))] += w*src
                law = new; done += 1
        G = B @ cov @ B.T; Gi = np.linalg.inv(G)
        dens = (2*math.pi)**(-r/2)/math.sqrt(np.linalg.det(G)); ratios = []; pts = []
        ctr = [round(mean[i]) for i in free]; span = 14 if k == 2 else 7
        for off in itertools.product(range(-span, span+1), repeat=r):
            c = [a+o for a, o in zip(ctr, off)]
            if any(a < 0 or a >= s for a, s in zip(c, shape)): continue
            N = c[:k-1]; M = c[k-1:]; t = N+[q-sum(N)]+M+[d*q-sum(M)]
            y = B @ (np.array(t)-mean); Q = y @ Gi @ y
            if Q >= 1: continue
            w = law[tuple(c)]; inside = member(H, [a-b for a, b in zip(t, base)])
            assert inside or w == 0          # wrong coset: probability exactly 0
            zero += not inside
            if inside: ratios.append(w/(k*k*dens*math.exp(-Q/2)))
        line.append((min(ratios), max(ratios)))
        ctl.append(min(ratios)*k)     # control: covolume k instead of k^2
    print(f"  k={k} d={d}: exact/Gaussian within one deviation, |I|={[a*len(Z) for a in reps]}: "+", ".join(f"{a:.3f}..{b:.3f}" for a, b in line))
    say(f"k={k} d={d}: error shrinks and ends below 25%", max(1-line[-1][0], line[-1][1]-1) < min(.25, max(1-line[0][0], line[0][1]-1)))
say(f"control: with covolume k instead of k^2 the ratio must be off (smallest {min(ctl):.2f})", min(ctl) > 1.3)
say(f"points in the wrong coset have probability exactly 0 ({zero} points)", zero > 100)
sys.exit(not ok)
