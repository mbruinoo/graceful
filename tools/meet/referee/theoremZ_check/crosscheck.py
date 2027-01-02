"""Check of the checker: at N about 200,000, list the pile and verify the whole labelling number by number."""
import random
from common import *
import build_own as B
def full(v, P, lab, q, N):
    es = []
    def walk(n, par):
        es.append((lab[n], q if par is None else lab[par]))
        for c in n.ch: walk(c, n)
    walk(v, None)
    for n in P:
        if n.ch or n in lab: walk(n, None)
    used = {q} | {a for a, _ in es}; L_ = [abs(a-b) for a, b in es]
    pile = [s for s in range(N+1) if s not in used]
    L_ += [abs(s-q) for s in pile]
    assert len(es) + 1 + len(pile) == N+1 and sorted(L_) == list(range(1, N+1))
R = random.Random(3); done = two = miss = 0
T = [t for k in range(1, 8) for t in trees(k)]
while done < 300:
    V = R.choice(T); P = tuple(s for s in R.choice(T) if s != L)
    try: v, Pn, lab, q = B.theorem(V, P, 200000 + done % 48); full(v, Pn, lab, q, 200000 + done % 48); done += 1
    except B.Exception_D: two += 1
    except B.Fail: miss += 1
print('labellings listed in full and right: %d (two-star draws %d, draws lost to chance clashes %d)' % (done, two, miss))
