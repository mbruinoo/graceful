# freesum.py N..: totals of freeend.py + fam32 runs (out/feN.lab, out/feN.res): lines over all end dots, per tree (each line is seen from both ends, so halve)
import sys
for n in sys.argv[1:]:
    L = {l.split()[0]: int(l.split()[4]) for l in open(f'out/fe{n}.res') if 'CAPPED' not in l}; T = {}; miss = set()
    for l in open(f'out/fe{n}.lab'):
        a, b = l.split()
        if b in L: T[a] = T.get(a, 0) + L[b]
        else: miss.add(a)
    s = sorted((q for q in T.items() if q[0] not in miss), key=lambda q: q[1])
    print(n, 'trees', len(T), 'not fully decided', len(miss), 'fewest', s[:4], 'median', s[len(s) // 2][1] if s else '-', flush=True)
