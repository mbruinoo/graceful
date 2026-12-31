"""Structure test of the matching lemma of distinct_B_31dec.md section 3 (not used in the proof).
Triples (a, b, a+b mod N), b-a mod N in a random set of size Delta: 3-partite, every point in Delta triples if N is odd
and the set is symmetric enough; degrees of the third class are exactly Delta too (a -> 2a+t is one-to-one for odd N). P = 1."""
import numpy as np
rng = np.random.default_rng(3)
def run(N, Delta, eps, pT, coin=True):
    t = rng.choice(N, Delta, replace=False)
    a = np.repeat(np.arange(N), Delta); b = (a+np.tile(t, N)) % N; c = (a+b) % N
    E = np.stack([a, N+b, 2*N+c], 1); alive = np.ones(3*N, bool); hitM = np.zeros(3*N, bool); p = 1.; worst = 0; steps = 0
    while p > pT:
        D = p*p*Delta; deg = np.bincount(E.ravel(), minlength=3*N); dv = deg[alive]
        spread = np.abs(dv/D-1).std(); worst = max(worst, spread)
        sel = rng.random(len(E)) < eps/D; F = E[sel]
        cnt = np.bincount(F.ravel(), minlength=3*N); good = (cnt[F] == 1).all(1); hitM[F[good].ravel()] = True
        s = min((1-eps/D)**dv.max(), 1-eps); alive2 = alive & (cnt == 0)
        if coin: alive2 &= rng.random(3*N) < s/(1-eps/D)**deg
        alive = alive2; E = E[alive[E].all(1)]; p *= s if coin else 1-eps; steps += 1
    return 1-hitM.mean(), worst, steps
print("Delta  eps   left without a triple   (1/Delta)^(1/3)   largest spread of degrees   bites")
for Delta in (50, 200, 800):
    x = Delta**(-1/3); e = x/2
    l, w, s = run(4001, Delta, e, x); print(f"{Delta:5d} {e:.3f}   {l:.3f}                   {x:.3f}             {w:.3f}                       {s}")
