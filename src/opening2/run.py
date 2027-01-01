"""usage: python3 run.py GROUP [part of a family name]   (GROUP: B, A, C, or B2 = B with the repaired start)"""
import sys, time, gc
import trees as T
from lemma import P, run

n6 = 10 ** 6
G = {}
G['B'] = [
    ('scales of degree, leaf hubs', lambda: T.scales(n6), {}),
    ('hubs in a path', lambda: T.hubpath(n6), {}),
    ('shared middle, chain (forced)', lambda: T.shared(n6), {}),
    ('shared middle, random, 3 hubs each', lambda: T.shared(n6, arity=2, order='rand'), {}),
    ('shared middle, star', lambda: T.shared(n6, order='star'), {}),
    ('random tree deg<=4 plus hubs', lambda: T.random_hubs(n6), {}),
    ('uniform attachment plus hubs', lambda: T.random_attach_hubs(n6), {}),
    ('cluster of smaller hubs, chain (forced)', lambda: T.shared(n6, cluster=8), {}),
    ('cluster, 3 per middle (forced)', lambda: T.shared(n6, cluster=10, arity=3), {}),
    ('hubs in a path, L=32', lambda: T.hubpath(n6), dict(L=32)),
]
G['A'] = [
    ('cluster of smaller hubs, chain (forced)', lambda: T.near_hubs_forced(n6, arity=1, cluster=40), {}),
    ('non-leaves next to hubs, legs of 2', lambda: T.near_hubs(n6), {}),
    ('next to hubs, forced sites', lambda: T.near_hubs_forced(n6), {}),
    ('next to hubs, forced, 4 per middle', lambda: T.near_hubs_forced(n6, arity=3, seed=2), {}),
    ('long legs of 40 nodes', lambda: T.long_legs(n6), {}),
    ('legs of 2, n=1e5', lambda: T.near_hubs(10 ** 5, d=1200), {}),
]
G['C'] = [
    ('caterpillar spines, leaf at every node', lambda: T.spines(n6), dict(Sfrac=1 / 10)),
    ('spines, leaf at every 3rd node', lambda: T.spines(n6, pat=(1, 0, 0)), dict(Sfrac=1 / 10, D2=3, ell=9000)),
    ('spines, pendant path of 2 at every node', lambda: T.spines(n6, pat=(2,), shape='chain'), dict(Sfrac=1 / 10)),
    ('spines with leaf hubs put in', lambda: T.spines(n6, hubs=1, hubd=1500), dict(Sfrac=1 / 10)),
    ('spines, 3 leaf hubs deg 3500', lambda: T.spines(n6, hubs=3, hubd=3500, seed=5), dict(Sfrac=1 / 10, sp=0.02)),
    ('spines, Lambda=8 M=280', lambda: T.spines(n6), dict(Sfrac=1 / 20, Lam=8, M=280, ell=16000)),
    ('spines, n=1e5, ell=2000', lambda: T.spines(10 ** 5, length=8000), dict(Sfrac=1 / 10, ell=3000)),
]
G['B2'] = [(n, m, dict(kw, start='repaired')) for n, m, kw in G['B']]
for name, make, kw in G[sys.argv[1]]:
    if len(sys.argv) > 2 and sys.argv[2] not in name:
        continue
    t0 = time.time(); adj = make(); gc.freeze()
    for order in ('small', 'large') if sys.argv[1] != 'C' else ('small',):
        r = run(adj, P(order=order, **kw))
        print(name, '|', 'n=%d' % len(adj), order, '|', r, flush=True)
    print('   (%.0fs)' % (time.time() - t0), flush=True)
    del adj
