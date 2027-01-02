#!/usr/bin/env python3
"""Lead, on random trees: is every A1 failure of the class row inside the predicted remainder?
Remainder = z has exactly one branch e off the way, no 2 among the grouped children of z and e leaves one 1, no awkward low node."""
import random, collections
import rows, gen
from main import SIZES
from list import STATS, Tree
rnd = random.Random(11); res = collections.Counter(); ex = {}; done = 0
import time; t0 = time.time()
while done < 1500 and time.time()-t0 < 3000:
    adj = {}; q = gen.node(adj); z = gen.node(adj, q); p = gen.node(adj, z)
    way = [z]
    for _ in range(rnd.choice([0, 0, 0, 1, 2, 3, 4])): way.append(gen.node(adj, way[-1]))
    v = way[-1]
    menu = [m for m in gen.MENU if m != '0']
    for _ in range(rnd.choice([1, 1, 2, 3])): gen.hang(adj, z, [(tuple(rnd.choice([(), ((),), ((), ()), (((),),)]) for _ in range(rnd.randint(1, 3))))])
    for x in way[1:]:
        if rnd.random() < 0.5: gen.hang(adj, x, gen.MENU[rnd.choice(menu)])
    if len(adj[v]) < 2: gen.hang(adj, v, [()])
    if rnd.random() < 0.2: gen.hang(adj, rnd.choice([p, q]), gen.MENU[rnd.choice(['p2', 'cherry', 'p3'])])
    if any(len(adj[x]) == 1 and x not in (p, q) for h in (p, q) for x in adj[h]) or len(adj) > 24: continue
    a, b = rnd.choice(SIZES); a += rnd.randrange(3); b += rnd.randrange(3)
    T = Tree(adj, p, q, v); T.root()
    if not any(T.W(x, a, b) for x in adj if x not in (p, q) and x not in T.way): continue
    done += 1; ok = False
    for P_, Q_, A_, B_ in ((p, q, a, b), (q, p, b, a)):
        for odd in (False, True):
            T3 = Tree(adj, P_, Q_, v); T3.root()
            try: rows.rowA2(T3, A_, B_, len(adj)-1+a+b, z, True, odd); ok = True; break
            except Exception as e: pass
        if ok: break
    off = [c for c in T.kids[z] if c not in T.way and c != p]
    awk = [x for i, x in enumerate(T.way) if x != q and (len(T.way)-1-i) % 2 == 0 and any(T.lo(y) for y in T.gr([c for c in T.kids[x] if c not in T.way and c != p])[1])]
    left = T.gr(T.kids[off[0]])[1] if len(off) == 1 else None
    inrem = len(off) == 1 and len(left) == 1 and not T.lo(left[0]) and not awk
    res[('class row' if ok else 'NOT', 'in remainder' if inrem else 'outside')] += 1
    if not ok and not inrem: ex.setdefault(len(adj), (adj, p, q, v, a, b))
print('A1 trees', done, dict(res))
for k in sorted(ex)[:3]: print(ex[k])
