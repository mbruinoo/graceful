# the trees at the case boundary (b just above i/20), with a larger core
import random, run as R
for ds in [(4,), (2,2), (5,), (6,), (7,), (8,)]:
    A = R.G(ds); i = 20000*A.k; random.seed(5)
    for diff in ([False, True] if len(ds) == 1 else [False]):
        b = i//20; core = R.path(i); h = R.bunch(core, A.k, [round(t*(i-1)/b) for t in range(b+1)], "one")
        try: print(ds, diff, R.build(A, core, h, diff), "ok", flush=True)
        except R.Fail as e: print(ds, diff, "fail", e, flush=True)
