# All "stuck" graceful labellings (no removable leaf, Lemma LR) of the path P_k and of a few small trees,
# written as wfind seed lines "<group> a-b ...".  Group name = P<k> (all stuck labellings of P_k, both
# orientations) plus the two non-path seeds of seeds/hard13.out, hard15.out.
import sys, itertools
sys.path.insert(0, '../leafy2'); from lib import norm, removable
def path_labellings(k):
    m = k - 1; out = []
    def rec(seq, used, lens):
        if len(seq) == k: out.append(list(seq)); return
        for l in range(m + 1):
            if l in used: continue
            d = abs(l - seq[-1])
            if d in lens: continue
            seq.append(l); used.add(l); lens.add(d); rec(seq, used, lens); seq.pop(); used.discard(l); lens.discard(d)
    for s in range(m + 1): rec([s], {s}, set())
    return out
K = int(sys.argv[1]) if len(sys.argv) > 1 else 9
for k in range(5, K + 1):
    seen = set()
    for seq in path_labellings(k):
        E = norm([(seq[i], seq[i + 1]) for i in range(k - 1)])
        if E in seen: continue
        seen.add(E)
        if not removable(E): print(f'P{k}', ' '.join(f'{a}-{b}' for a, b in E))
    if k == 7: print('forks7 2-4 4-5 3-6 0-4 1-6 0-6'); print('forks7 2-4 1-2 0-3 2-6 0-5 0-6')
    if k == 8: print('spider115 2-3 2-4 1-4 3-7 0-5 0-6 0-7'); print('spider115 4-5 3-5 3-6 0-4 2-7 1-7 0-7')
