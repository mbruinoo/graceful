#!/usr/bin/env python3
"""Notes/zero_two_piles.md, section 10: which cases of section 4 are left if an awkward low node with a deep branch is closed by Lemma 4 of notes/zero_one_pile.md?
Only the case list is counted here; that lemma itself is not tested. usage: shallow.py trees"""
import sys, random, collections
import written as w
C = collections.Counter(); old = w.exchange
def look(t, Q, left, awk, kind, start):
    plan = old(t, Q, left, awk, kind, start)
    def deep(i): return any(d >= 1 and len(t.ch[x]) % 2 for y in t.ch[Q[i]] if y not in Q and y not in t.size for d0, x in w.below(t, y) for d in [d0-1])
    open_ = [i for i in awk if not deep(i)]
    C['all P odd', plan['role']] += 1
    if not open_: C['every awkward low node has a deep branch'] += 1
    else: C['left', old(t, Q, left, open_, kind, start)['role']] += 1
    return plan
w.tp.EXCHANGE = look
for gen, seeds in ((w.odd, (1, 2, 3)), (w.tp.ways, (1, 2, 3))):
    for s in seeds:
        r = random.Random(s)
        for t in gen(int(sys.argv[1]), s):
            H = 10**(6*t.n); p, q = t.size
            try: w.once(w.Tree(t.n, t.E, {p: H+r.randrange(4), q: H+r.randrange(4)}, t.v), r, collections.Counter())
            except w.Wrong as e: C['failure '+str(e)] += 1
for k, c in sorted(C.items(), key=str): print(k, c)
