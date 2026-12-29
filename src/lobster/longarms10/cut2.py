# cut2.py: LONG_ARMS_10.md section 5, height 2 (coarse): two height-1 branches (stored labellings from cut.py's moves,
# widest margin per root position) under a third parent stretch.  A lower bound.  usage: python3 cut2.py w seconds
import sys, random, time, collections
from fractions import Fraction as Q
sys.path.insert(0, '../longarms6'); sys.path.insert(0, '../longarms9')
import ride, cut
from moves import match
def stored(w, per=60):
    total = 2 + w; best = {}
    for k in range(1, 61):
        t = Q(k, 60)
        P = ride.stretch(Q(1), t)
        if not P: continue
        cut.SH = [Q(j, 40) for j in range(1, 40)]
        for name, Z in cut.cands(P, ride.whole(Q(1)), Q(w)):
            z = ride.rootpos(Z); b = int(z*per/total)
            Z['edges'] = [list(e) for e in Z['edges']]
            if not match(Z): continue
            try: m = ride.check(Z)[1]
            except AssertionError: continue
            if b not in best or m > best[b][0]: best[b] = (m, Z)
    return [best[b][1] for b in sorted(best) if best[b][0] >= Q(1, 100)]
if __name__ == '__main__':
    w = Q(sys.argv[1]); sec = float(sys.argv[2]); S = stored(w); total = 2*(2+w) + w
    print('parent stretches %s: %d stored height-1 labellings' % (w, len(S)), flush=True)
    bins = 100; hit = collections.defaultdict(set); rng = random.Random(1); t0 = time.time()
    cut.SH = [Q(j, 16) for j in range(1, 16)]
    pairs = [(P, F) for P in S for F in S]; rng.shuffle(pairs)
    n = 0
    for P, F in pairs:
        if time.time()-t0 > sec: break
        n += 1
        for name, Z in cut.cands(ride.copy(P), ride.copy(F), w):
            z = ride.rootpos(Z); b = min(int(z*bins/total), bins-1)
            if b in hit[name]: continue
            Z['edges'] = [list(e) for e in Z['edges']]
            if not match(Z): continue
            try: m = ride.check(Z)[1]
            except AssertionError: continue
            if m >= Q(1, 200): hit[name].add(b)
    print('  %d of %d branch pairs tried' % (n, len(pairs)))
    cut.show(hit, bins)
