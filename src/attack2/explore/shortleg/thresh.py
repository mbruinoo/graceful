import sys, collections
sys.dont_write_bytecode = True
# group by the j shortest legs; report max N with a block and the failures at N <= that max
j = int(sys.argv[1]); files = sys.argv[2:]
d = collections.defaultdict(list)
for f in files:
    for line in open(f):
        w = line.split()
        if len(w) < 5: continue
        N, sl, st = int(w[0]), int(w[1]), w[2]
        legs = []
        for x in w[4:]:
            if x.startswith('('): break
            legs.append(int(x))
        d[tuple(legs[:j])].append((N, st, tuple(legs)))
for key in sorted(d):
    rows = d[key]; maxsat = max([N for N, st, l in rows if st == 'SAT'], default=None)
    minfail = min([N for N, st, l in rows if st != 'SAT'], default=None)
    below = [l for N, st, l in rows if st != 'SAT' and maxsat and N <= maxsat]
    Nmax = max(N for N, st, l in rows)
    print(key, 'maxN with block', maxsat, '| first failure N', minfail, '| range to', Nmax, '| failures at N<=maxN:', len(below), below[:12])
