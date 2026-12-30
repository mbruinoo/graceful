"""3. The lemma's constant (section 6): largest dist^2/eps^2 found, k=2..7, d=1,2; the proof allows 220."""
from common import *
from lemma_dist import dist2
import sys
rng = random.Random(2)
def eps2(k, d, al, be):
    t = 0
    for z in patterns(k, d):
        F = [al[y]+sum(be[(y-c) % k] for c in z) for y in range(k)]
        t += sum(cd(a-b)**2 for a in F for b in F)
    return t/k**(d+2)
worst = 0
for d in (1, 2):
    for k in range(2, 8):
        w = 0
        for start in range(12 if d == 2 and k > 5 else 40):
            sc = rng.choice([.02, .1, .3, 1]); mu = rng.randrange(k)
            al = [-d*mu*y/k+sc*rng.random() for y in range(k)]; be = [mu*e/k+sc*rng.random() for e in range(k)]
            r = dist2(k, d, al, be)/max(eps2(k, d, al, be), 1e-12); st = .2
            for step in range(60 if d == 2 and k > 5 else 200):
                a2 = al[:]; b2 = be[:]
                (a2 if rng.random() < .5 else b2)[rng.randrange(k)] += rng.gauss(0, st)
                e = eps2(k, d, a2, b2)
                if e < 1e-9: continue
                r2 = dist2(k, d, a2, b2)/e
                if r2 > r: r, al, be = r2, a2, b2
                else: st = max(st*.98, .005)
            w = max(w, r)
        print(f"  d={d} k={k}: worst ratio {w:.3f}"); worst = max(worst, w)
good = worst <= 220
print(("pass  " if good else "FAIL  ")+f"lemma: worst ratio {worst:.3f} <= 220")
# control: forget the k slopes (keep only the constants): ratio must blow up
c = 1e9
for k in range(2, 8):
    al = [-y/k+1e-4*rng.random() for y in range(k)]; be = [e/k+1e-4*rng.random() for e in range(k)]
    c = min(c, dist2(k, 1, al, be, [0])/eps2(k, 1, al, be))
bad = c > 220
print(("pass  " if bad else "FAIL  ")+f"control: without the slopes the ratio must exceed 220 (smallest seen {c:.3g})")
sys.exit(not (good and bad))
