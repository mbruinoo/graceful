# python3 check_settled31.py [settled31_all8.txt]: tests each labelling from the definition. Node 2i = spine step i, 2i+1 = its leaf.
import sys, os
f = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), 'settled31_all8.txt')
good = bad = 0
for line in open(f):
    head, lab = line.split('|'); _, w, x, t, a, b = head.split(); x, t, a, b = map(int, (x, t, a, b))
    L = len(w); p = list(map(int, lab.split()))
    nodes = [v for v in range(2*L) if v % 2 == 0 or w[v//2] == '1']
    side = lambda v: ((v//2) & 1) ^ (v & 1)
    n = len(nodes); m = [sum(side(v) == s for v in nodes) for s in (0, 1)]
    ok = all(sorted(p[v] for v in nodes if side(v) == s) == list(range(m[s])) for s in (0, 1))
    edges = [(2*i, 2*i+1) for i in range(L) if w[i] == '1'] + [(2*i, 2*i+2) for i in range(L-1)]
    ok = ok and len(edges) == n-1 and sorted(p[u]+p[v] for u, v in edges) == list(range(n-1)) and p[x] == t
    for end, k, step in ((0, a, 0), (2*(L-1), b, L-1)):
        if x//2 != step and k < 4:
            size = m[side(end)]; q = p[end]
            ok = ok and q % 2 == k % 2 and (q <= size-6 if k//2 else q >= 5)
    good += ok; bad += not ok
print('labellings', good+bad, 'right', good, 'wrong', bad)
