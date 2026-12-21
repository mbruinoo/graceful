# restab.py RFILE: live/dead against ext / grow / run1..3 restriction flags, by s (rows from ./restrict)
import sys
from collections import defaultdict
C = defaultdict(int); S = set()
for ln in open(sys.argv[1]):
    p = ln.split()
    if p[0] != 'R': continue
    s, live = int(p[2]), int(p[3]); fl = dict(zip(p[5::2], map(int, p[6::2])))
    S.add(s)
    for k, v in fl.items(): C[(s, k, live, v)] += 1
print("s  flag : live&flag live&!flag dead&flag dead&!flag   P(live|flag) P(live|!flag)")
for s in sorted(S):
    for k in ['ext', 'grow', 'run3', 'run2', 'run1']:
        a, b, c, d = C[(s, k, 1, 1)], C[(s, k, 1, 0)], C[(s, k, 0, 1)], C[(s, k, 0, 0)]
        print(s, "%-5s" % k, a, b, c, d, " %.3f %.3f" % (a / max(1, a + c), b / max(1, b + d)))
