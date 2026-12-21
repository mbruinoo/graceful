# excfam.py J KIND NMAX: candidate families for the one-spare exceptions, J spares on v.  S = '(' + '()' * J
#  star  : stem of L edges to c; c carries stars with a and b leaves            D(L; a, b)
#  hook  : the same, but the second star hangs one dot further out, and that dot has one leaf   H(L; a, b)
#  shape FILE J: classify the trees printed by exc (core = T without its leaves other than v)
import sys, re
sys.path.insert(0, '.')
if sys.argv[1] == 'shape':
    from rules_lib import parse
    for l in open(sys.argv[2]):
        if 'left out' not in l: continue
        t = l.split()[0]; P, _ = parse(t); n = len(P); deg = [0] * n
        for i, p in enumerate(P):
            if p >= 0: deg[i] += 1; deg[p] += 1
        leaf = [i > 0 and deg[i] == 1 for i in range(n)]; core = [i for i in range(n) if not leaf[i]]; ch = {i: [k for k in core if P[k] == i] for i in core}; load = {i: sum(leaf[k] and P[k] == i for k in range(n)) for i in core}
        c = 0; stem = []
        while len(ch[c]) == 1: stem.append(load[c]); c = ch[c][0]
        def leg(i): return [load[i]] + (leg(ch[i][0]) if ch[i] else []) if len(ch[i]) <= 1 else ['branch']
        print(n, t, 'leaves along the leg from v', stem, 'on c', load[c], 'other legs', sorted(map(leg, ch[c]), key=str))
else:
    J, K, N = int(sys.argv[1]), sys.argv[2], int(sys.argv[3])
    for n in range(8, N + 1):
        for L in range(1, n):
            for a in range(1, 9 if K == "hook" else 4):
                for b in range(1, n):
                    B = '(' + '()' * b + ')'; A = '(' + '()' * a + ')'; s = J + 1 + L + (1 + a + 1 + b if K == 'star' else 1 + a + 2 + 1 + b)
                    if s != n or (K == 'star' and b <= a): continue
                    print('(' + '()' * J + '(' * L + A + (B if K == 'star' else '(()' + B + ')') + ')' * L + ')')
