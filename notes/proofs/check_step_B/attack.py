"""8. Attempts to break the proof (section 12): shared parents, H for larger k, the lemma's constant as k grows, the final ratio."""
from common import *
from lemma_dist import dist2
from collections import Counter
from fractions import Fraction
import sys
rng = random.Random(8); ok = True
def say(name, good):
    global ok; ok &= good; print(("pass  " if good else "FAIL  ")+name)
# (1) free leaves sharing a parent: exact law of the counts given x on R, by enumerating trees' free leaves, against the product formula
def conv(law, k, z):
    new = Counter()
    for t, w in law.items():
        for y in range(k): new[tuple(a+b for a, b in zip(t, vec(k, (z,), y)))] += w
    return new
same = True; differs = 0
for k in (2, 3, 4):
    for _ in range(4):
        par = [rng.randrange(3) for _ in range(6)]            # 6 free leaves on 3 parents: some parent is shared
        xp = [rng.randrange(k) for _ in range(3)]
        direct = Counter()
        for ys in itertools.product(range(k), repeat=6):
            t = [0]*(2*k)
            for p, y in zip(par, ys): t[y] += 1; t[k+(y-xp[p]) % k] += 1
            direct[tuple(t)] += 1
        law = Counter({(0,)*(2*k): 1})
        for p in par: law = conv(law, k, xp[p])
        same &= law == direct
        # control: parents averaged too (x on R not fixed): no longer the product of the averaged terms
        avg = Counter(); single = Counter()
        for q in itertools.product(range(k), repeat=3):
            l = Counter({(0,)*(2*k): 1})
            for p in par: l = conv(l, k, q[p])
            for t, w in l.items(): avg[t] += Fraction(w, k**9)
        l = Counter({(0,)*(2*k): Fraction(1)})
        for p in par:
            n = Counter()
            for t, w in l.items():
                for z in range(k):
                    for y in range(k): n[tuple(a+b for a, b in zip(t, vec(k, (z,), y)))] += w/k**2
            l = n
        differs += l != avg
say("given x on R, leaves on a shared parent add independently (exact)", same)
say(f"control: without fixing x on R independence must fail ({differs} of 12)", differs > 0)
# (2) H for larger k: rank 2k-2 and index k, together with H killing Lambda, make H exact
def index(k, d):
    R = hermite([[r[i] for i in range(2*k) if i not in (k-1, 2*k-1)] for r in gens(k, d)]); p = 1
    for c, r in R: p *= abs(r[c])
    return p if len(R) == 2*k-2 else None
kills = lambda k, d: all(sum(-d*y*g[y]+y*g[k+y] for y in range(k)) % k == 0 for g in gens(k, d))
say("H exact: d=1, k<=30", all(index(k, 1) == k and kills(k, 1) for k in range(2, 31)))
say("H exact: d=2, k<=18", all(index(k, 2) == k and kills(k, 2) for k in range(2, 19)))
# (3) the lemma as k grows, with functions chosen to fool it: slow bends, full turns made unevenly, chirps, steps, single spikes, half slopes
def eps2(k, d, al, be):
    zs = patterns(k, d) if k**d <= 700 else [tuple(rng.randrange(k) for _ in range(d)) for _ in range(700)]
    t = 0
    for z in zs:
        F = [al[y]+sum(be[(y-c) % k] for c in z) for y in range(k)]
        t += sum(cd(a-b)**2 for a in F for b in F)
    return t/len(zs)/k**2
def shapes(k):
    T = [e/k for e in range(k)]
    for s in (.03, .2, .5):
        yield "bend", [s*math.sin(2*math.pi*x) for x in T]
        yield "uneven turn", [x+s*math.sin(2*math.pi*x)/3 for x in T]
        yield "step", [s*(x < .5) for x in T]
        yield "spike", [s*(x == 0) for x in T]
        yield "half slope", [s*x for x in T]
        yield "chirp", [s*k*x*x for x in T]
worst = {}
for k in (4, 8, 16, 32):
    for d in (1, 2):
        w = (0, "")
        for name, be in shapes(k):
            m = [sum(math.cos(2*math.pi*b) for b in be), sum(math.sin(2*math.pi*b) for b in be)]
            for al in ([0.0]*k, [-d*x for x in be], [d*x for x in be], [-d*y/k for y in range(k)]):
                e = eps2(k, d, al, be)
                if e > 1e-9: w = max(w, (dist2(k, d, al, be)/e, name))
        worst[k, d] = w
print("  worst ratio by k and d: "+", ".join(f"k={k} d={d}: {w:.2f} ({n})" for (k, d), (w, n) in worst.items()))
say("lemma: no growth towards 220 up to k=32", max(w for w, n in worst.values()) < 22)
# final ratio: log of (rest of C)/(ball) does not contain q and falls with k
lr = lambda k, c=3630: math.log(1/.45)-c*k/330+(k-1)*math.log(330*9.8*math.pi**2)
say(f"final ratio falls with k: log {lr(2):.1f} at k=2, slope {lr(3)-lr(2):.2f}", lr(2) < -9 and lr(3) < lr(2))
say("control: with rho^2 = 3000 k^2/q the ratio must blow up for large k", lr(100, 3000) > 0)
sys.exit(not ok)
