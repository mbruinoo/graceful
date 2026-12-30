"""4. Covariance (section 7): exact identity, the bounds 0.4 and 4.9, and the cubic remainder."""
from common import *
import sys, cmath
rng = random.Random(3); ok = True
def say(name, good):
    global ok; ok &= good; print(("pass  " if good else "FAIL  ")+name)
def rW(k, size=1.0):
    a = [rng.gauss(0, 1) for _ in range(k)]; b = [rng.gauss(0, 1) for _ in range(k)]
    if rng.random() < .3: b = [0.0]*k
    elif rng.random() < .3: a = [0.0]*k
    a = [x-sum(a)/k for x in a]; b = [x-sum(b)/k for x in b]; v = a+b
    r = math.sqrt(sum(x*x for x in v)); return [x*size/r for x in v]
def F(k, z, eta): return [eta[y]+sum(eta[k+(y-c) % k] for c in z) for y in range(k)]
def var(p, X):
    mu = sum(a*b for a, b in zip(p, X)); return sum(a*(b-mu)**2 for a, b in zip(p, X))
err = 0; lo = 9; hi = 0; remw = 0; decw = 0; con = 9; offW = 0
for it in range(3000):
    k = rng.randrange(2, 8); d = rng.choice([1, 2]); Z = patterns(k, d); eta = rW(k)
    u = [1/k]*k
    ident = sum(var(u, F(k, z, eta)) for z in Z)/len(Z)
    err = max(err, abs(ident-(sum(x*x for x in eta[:k])+d*sum(x*x for x in eta[k:]))/k))
    shifted = [x+1 for x in eta]
    offW = max(offW, abs(sum(var(u, F(k, z, shifted)) for z in Z)/len(Z)-(sum(x*x for x in shifted[:k])+d*sum(x*x for x in shifted[k:]))/k))
    lam = rW(k, .1/math.sqrt(5)); P = {}
    for z in Z:
        w = [math.exp(a) for a in F(k, z, lam)]; s = sum(w); P[z] = [a/s for a in w]
    # worst pattern counts allowed: half the average on the patterns that help most (sum of counts kept free = harsher)
    vs = [var(P[z], F(k, z, eta)) for z in Z]
    lo = min(lo, .5*sum(vs)/len(Z)*k); hi = max(hi, 2*sum(vs)/len(Z)*k)
    con = min(con, min(vs)*k)
    # expansion: |log E e^{iU} + E U^2/2| <= 0.27 b E U^2, b = max|U| <= 1/2, E U = 0
    z = rng.choice(Z); X = F(k, z, eta); mu = sum(a*b for a, b in zip(P[z], X)); X = [a-mu for a in X]
    b0 = max(map(abs, X))
    if b0 > 1e-9:
        b = rng.choice([.5, .2, .05]); U = [a*b/b0 for a in X]
        E2 = sum(p*a*a for p, a in zip(P[z], U)); L = cmath.log(sum(p*cmath.exp(1j*a) for p, a in zip(P[z], U)))
        remw = max(remw, abs(L+E2/2)/(b*E2))
say(f"identity E_z Var_y = (|alpha|^2 + d|beta|^2)/k on W, largest error {err:.1e}", err < 1e-12)
say(f"control: the identity must fail off W (difference {offW:.2f})", offW > .1)
say(f"0.4 <= k eta'Gamma eta/(q|eta|^2) <= 4.9: seen {lo:.3f} to {hi:.3f}", lo >= .4 and hi <= 4.9)
say(f"control: with one pattern only the lower bound 0.4 must fail (seen {con:.4f})", con < .4)
say(f"cubic remainder: largest |Rem|/(b E U^2) {remw:.3f} <= 0.27", remw <= .27)
# decay: |prod| <= exp(-q dist^2/(165 k)); dist from eta to the lattice Lambda* via the lemma's distance (k * dist2)
from lemma_dist import dist2
bad = 0; naive = 0; tight = 9e9
for it in range(1500):
    k = rng.randrange(2, 6); d = rng.choice([1, 2]); Z = patterns(k, d); mu = rng.randrange(k)
    base = [-d*mu*y/k for y in range(k)]+[mu*e/k for e in range(k)]
    eta = [a+rng.choice([.01, .1, 1])*rng.gauss(0, 1) for a in base]
    lam = rW(k, .1/math.sqrt(5)); lg = 0
    for z in Z:
        w = [math.exp(a) for a in F(k, z, lam)]; s = sum(w); X = F(k, z, eta)
        lg += math.log(max(1e-300, abs(sum(a/s*cmath.exp(2j*math.pi*x) for a, x in zip(w, X)))))
    lg = .5*lg/len(Z)        # per node, with half the average count
    D = dist2(k, d, eta[:k], eta[k:])
    bad += lg > -D/165+1e-12
    if D > 1e-9: tight = min(tight, -lg/D)
    m1 = sum(eta[:k])/k; m2 = sum(eta[k:])/k
    n2 = (sum((x-m1)**2 for x in eta[:k])+sum((x-m2)**2 for x in eta[k:]))/k
    naive += lg > -n2/165
say(f"decay bound with distance to the lattice: 0 failures wanted, {bad} seen (smallest rate {tight:.2f}, needed {1/165:.4f})", bad == 0)
say(f"control: with plain |eta| instead of the distance it must fail ({naive} times)", naive > 0)
sys.exit(not ok)
