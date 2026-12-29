# cut.py: LONG_ARMS_10.md section 5 (coarse).  Parent stretch cut in two (longarms9/moves.py joins2 and the one rule),
# lengths comparable.  The root position z is read off a fine grid of the two free numbers (where the parent child is
# rooted, t, and the share of the parent stretch next to the junction); every hit is checked exactly.  Which block orders
# carry the coverage?  usage: python3 cut.py w nT   (two end stretches of length 1, parent stretch w)
import sys, os, itertools, collections
from fractions import Fraction as Q
sys.path.insert(0, '../longarms6'); sys.path.insert(0, '../longarms9')
import ride
from moves import match
SH = [Q(k, int(os.environ.get('SH', 320))) for k in range(1, int(os.environ.get('SH', 320)))]
def cands(P, F, w):
    A = P['root']
    Z0 = {'ln': {**P['ln'], **F['ln']}, 'junction': set(P['junction'] | F['junction'])}
    for share in [None] + SH:
        ln = dict(Z0['ln']); Z = {'ln': ln, 'junction': set(Z0['junction'])}
        u = ride.new(Z, 0, True); i = P['order'].index(A)
        if share is None: rs = [ride.new(Z, w)]
        else: rs = [ride.new(Z, w*share), ride.new(Z, w*(1-share))]
        base = P['order'][:i+1] + [u, rs[0]] + P['order'][i+1:]
        links = [None] if share is None else ['fb', 'tf']
        for above in (True, False):
            line = base + F['order'] if above else F['order'] + base
            for j in ([None] if share is None else range(len(line)+1)):
                order = line if j is None else line[:j] + [rs[1]] + line[j:]
                if order.index(u) != order.index(A)+1 or order.index(rs[0]) != order.index(u)+1: continue
                for link in links:
                    ed = [list(e) for e in P['edges']] + [list(e) for e in F['edges']]
                    ed += [[None, (A, 'top', 1), (u, 'bot', 0)], [None, (u, 'bot', 0), (rs[0], 'bot', 0)], [None, (u, 'bot', 0), (F['root'], 'free', 1)]]
                    if link == 'fb': ed.append([None, (rs[0], 'free', 1), (rs[1], 'bot', 0)])
                    if link == 'tf': ed.append([None, (rs[0], 'top', 1), (rs[1], 'free', 0)])
                    name = ('uncut' if share is None else 'cut') + (' F above' if above else ' F below')
                    if j is not None:
                        ref = ['bottom'] + ['A' if b == A else 'u' if b == u else 'R1' if b == rs[0] else 'F' if b == F['root'] else 'B' for b in line] 
                        name += ', R2 just above ' + ref[j] + (', R1 free' if link == 'fb' else ', R2 free')
                    yield name, {'order': order, 'ln': ln, 'junction': Z['junction'], 'edges': ed, 'root': rs[-1]}
def scan(w, nT, size=1, bins=300):
    total = 2*size + w; hit = collections.defaultdict(set); keep = {}
    for k in range(1, nT+1):
        t = Q(k, nT)*size
        P = ride.stretch(Q(size), t)
        if not P: continue
        for name, Z in cands(P, ride.whole(Q(size)), Q(w)):
            z = ride.rootpos(Z); b = int(z*bins/total)
            if b >= bins: b = bins-1
            if b in hit[name]: continue
            Z['edges'] = [list(e) for e in Z['edges']]
            if not match(Z): continue
            try: m = ride.check(Z)[1]
            except AssertionError: continue
            if m < Q(1, 200): continue
            hit[name].add(b)
    return hit
def show(hit, bins=300):
    allb = set().union(*hit.values()) if hit else set()
    one = set().union(*[v for k, v in hit.items() if k.startswith('uncut')])
    print('  one rule alone: %.3f of root positions; with the cut: %.3f' % (len(one)/bins, len(allb)/bins))
    got = set()
    while True:
        k = max(hit, key=lambda k: len(hit[k]-got))
        if len(hit[k]-got) < bins*.02: break
        got |= hit[k]; print('    %-50s -> %.3f   (alone %.3f)' % (k, len(got)/bins, len(hit[k])/bins))
    miss = sorted(set(range(bins)) - allb); runs = []
    for b in miss:
        if runs and b == runs[-1][1]+1: runs[-1][1] = b
        else: runs.append([b, b])
    print('  missed (share of the length):', [(round(a/bins, 3), round((b+1)/bins, 3)) for a, b in runs])
if __name__ == '__main__':
    for w in [Q(x) for x in sys.argv[1:-1]]:
        print('end stretches 1 and 1, parent stretch %s' % w, flush=True); show(scan(w, int(sys.argv[-1])))
