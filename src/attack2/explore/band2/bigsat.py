# Random arm vectors at k = 20..40: does CP-SAT find a band placement (graceful + (i) + (ii) + chain)?
import sys, random, time
from bandsat import run, show
from bandlib import criterion, labelling, verify
k = int(sys.argv[1]); smax = int(sys.argv[2]); trials = int(sys.argv[3]); ps = list(map(int, sys.argv[4].split(',')))
to = float(sys.argv[5]); seed = int(sys.argv[6]) if len(sys.argv) > 6 else 1
random.seed(seed)
for tr in range(trials):
    sizes = [random.randint(1, smax) for _ in range(k)]; beta = 1
    for p in ps:
        t0 = time.time(); st, P, wt = run(sizes, beta, p, to)
        line = 'k=%d beta=1 sizes=%s p=%d: %s %.1fs' % (k, ''.join(map(str, sizes)), p, st, time.time() - t0)
        if P: line += ' crit=%s verify=%s\n   %s' % (criterion(*P), verify(*labelling(*P), beta, sizes), show(P, sizes))
        print(line, flush=True)
        if P: break
