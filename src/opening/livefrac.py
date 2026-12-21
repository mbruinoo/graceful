# livefrac.py FILE...: live fraction of exact openings by s (rows "O tag s live line"), trees buildable
import sys
from collections import Counter
for f in sys.argv[1:]:
    c = Counter(); nb = nt = 0
    for l in open(f):
        if l[0] == 'T': nt += 1; nb += ' buildable 1 ' in l
        elif l[0] == 'O': p = l.split(); c[(int(p[2]), int(p[3]))] += 1
    print(f, "trees %d buildable %d |" % (nt, nb), ' '.join('s%d %.3f (%d/%d)' % (s, c[(s, 1)] / max(1, c[(s, 1)] + c[(s, 0)]), c[(s, 1)], c[(s, 1)] + c[(s, 0)]) for s in range(2, 9)))
