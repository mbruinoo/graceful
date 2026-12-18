# agg.py : final table from all out/*.out files.  For each instance and move set S in (L, LD, LDP, LDPT), status is
# "built" if some run with a move set contained in S built it (chains are verified separately by verify.py),
# "exhausted" if a run with exactly S (L-only or without RESERVE; RESERVE runs never report exhaustion as final)
# finished its search with no build, else "undecided" (every run hit its time cap).
import glob, sys, collections
SETS = ['L', 'LD', 'LDP', 'LDPT']
res = collections.defaultdict(dict)   # tag -> set -> status
reserve = set(f for f in glob.glob('out/*p1.out') + glob.glob('out/*p2.out'))
for f in glob.glob('out/*.out'):
    for line in open(f):
        p = line.split()
        if len(p) < 9 or p[3] not in SETS: continue
        tag, M, st = p[0], p[3], p[4]; res[tag]
        for S in SETS:
            if set(M) <= set(S):
                if st == 'built': res[tag][S] = 'built'
                elif st == 'exhausted' and M == S and f not in reserve and res[tag].get(S) != 'built': res[tag][S] = 'exhausted'
prefix = sys.argv[1] if len(sys.argv) > 1 else 'r'
groups = collections.defaultdict(collections.Counter)
for tag, d in res.items():
    if not tag.startswith(prefix): continue
    parts = tag.split('_'); size = parts[0]; kind = parts[-1]
    for S in SETS: groups[(size, kind, S)][d.get(S, 'undecided')] += 1
for key in sorted(groups, key=lambda k: (int(''.join(c for c in k[0] if c.isdigit()) or 0), k[1], SETS.index(k[2]))):
    c = groups[key]; tot = sum(c.values())
    print('%-6s %-7s %-5s built %3d/%d  exhausted %3d  undecided %3d' % (key[0], key[1], key[2], c['built'], tot, c['exhausted'], c['undecided']))
