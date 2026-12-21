# table.py: the benchmark table from out/b_*.res: found / trees, undecided or not built, median and mean best share of leaf-bearing dots served (all trees; not built = 0)
import glob, os, statistics as S
D = {}
for f in glob.glob('out/b_*.res'):
    fam, n = os.path.basename(f)[2:-4].rsplit('_', 1); R = []
    for l in open(f):
        w = l.split(); g = lambda k: w[w.index(k) + 1]; R.append((w[7], int(g('served')), int(g('of')), float(g('time'))))
    D[fam, int(n)] = R
print('| family | dots | found | full line, not all served | no full line | median share served | lowest | median time of the found, s |\n|---|---|---|---|---|---|---|---|')
for (fam, n), R in sorted(D.items()):
    if not R: continue
    sh = [a / b for _, a, b, _ in R]; t = [q[3] for q in R if q[0] == 'FOUND']
    print(f"| {fam} | {n} | {len(t)}/{len(R)} | {sum(q[0]=='BUILT' for q in R)} | {sum(q[0]=='SHORT' for q in R)} | {S.median(sh):.2f} | {min(sh):.2f} | {S.median(t):.1f} |" if t else f"| {fam} | {n} | 0/{len(R)} | {sum(q[0]=='BUILT' for q in R)} | {sum(q[0]=='SHORT' for q in R)} | {S.median(sh):.2f} | {min(sh):.2f} | – |")
