"""Section 6 with four or more piles: how many leaves of p does the exact dealing want?  Uses the author's
three.py (imported, read only), four piles of H times the rest each, H fixed while the rest grows."""
import os, random, sys, collections, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../../src/glue/giant_piles"))
import three
H = int(sys.argv[1]) if len(sys.argv) > 1 else 10000
end = time.time() + float(sys.argv[2] if len(sys.argv) > 2 else 420)
for k, n in [(3, 10), (3, 40), (3, 80), (4, 10), (4, 20), (4, 40), (4, 80)]:
    rnd = random.Random(1000 * k + n); why = collections.Counter(); ok = tot = 0
    for trial in range(5):
        if time.time() > end: break
        E = [(rnd.randrange(i), i) for i in range(1, n)]
        deg = collections.Counter(x for e in E for x in e)
        ps = rnd.sample(range(n), k); v = rnd.choice([x for x in range(n) if deg[x] > 1 or x in ps])
        t = three.Tree(n, E, {p: H * n for p in ps}, v)
        r = three.solve(t, rnd, collections.Counter(), tries=4); tot += 1
        if isinstance(r, dict): why.update(r)
        else: ok += 1
    print("piles %d, rest %3d nodes, each pile %d x rest: labelled %d of %d" % (k, n, H, ok, tot), dict(why.most_common(4)), flush=True)
