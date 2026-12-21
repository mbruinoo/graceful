# samp.py FILE [FEATURES]: sampled openings (rows "S tag n walk s status line"; status L / Li (live, found or inferred
# from a live deeper line of the same walk) / D (certified dead) / U (undecided)). Live fraction by s and family;
# with FEATURES=1 also P(live | feature) over decided rows.
import sys
from collections import defaultdict
from feat import TreeInfo
from mine_lib import features
rows = []; trees = {}
for l in open(sys.argv[1]):
    p = l.split()
    if p[0] == 'T':
        n = int(p[2]); adj = [[] for _ in range(n)]
        for e in p[3:]: a, b = map(int, e.split('-')); adj[a].append(b); adj[b].append(a)
        trees[p[1]] = adj
    elif p[0] == 'S':
        rows.append((p[1], int(p[3]), int(p[4]), p[5], tuple(map(int, p[6].split(',')))))
seen = set(); R = []
for r in rows:
    k = (r[0], r[1], r[2])
    if k in seen: continue
    seen.add(k); R.append(r)
def st(x): return 'L' if x in ('L', 'Li') else x
def bucket(s): return s if s <= 6 else (8 if s <= 8 else 10)
tab = defaultdict(lambda: defaultdict(int))
for tag, k, s, x, line in R:
    fam = tag.split('_')[0]; b = bucket(s)
    tab[('all', b)][st(x)] += 1; tab[(fam, b)][st(x)] += 1
fams = ['all', 'random', 'caterpillar', 'spider', 'lobster', 'tab']
print("live / dead / undecided by s (s = 7,8 -> 8; 9,10,11 -> 10)")
for f in fams:
    print("%-12s" % f, '  '.join("s%d %d/%d/%d" % (b, tab[(f, b)]['L'], tab[(f, b)]['D'], tab[(f, b)]['U']) for b in (2, 3, 4, 5, 6, 8, 10)))
if len(sys.argv) > 2:
    cnt = defaultdict(lambda: [0, 0, 0, 0]); TI = {t: TreeInfo(a) for t, a in trees.items()}
    for tag, k, s, x, line in R:
        if st(x) == 'U' or s < 3: continue
        live = st(x) == 'L'; b = 'small' if s <= 5 else 'big'
        for f, v in features(line, TI[tag]).items():
            if v is None: continue
            cnt[(b, f)][(0 if live else 1) + (0 if v else 2)] += 1
    print("\nfeature   s=3..5: P(live|f) P(live|!f) [live&f dead&f live&!f dead&!f]   s=6..11: same")
    for f in sorted({f for _, f in cnt}):
        o = []
        for b in ('small', 'big'):
            a, bb, c, d = cnt[(b, f)]
            o.append("%.2f %.2f [%d %d %d %d]" % (a / max(1, a + bb), c / max(1, c + d), a, bb, c, d))
        print("%-20s" % f, '   '.join(o))
