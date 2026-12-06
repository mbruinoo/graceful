from even import *
from run_even import solver

resid = {
    "22.13-I": lambda k: k % 4 == 0,
    "22.13-II": lambda k: k % 12 in (2, 6),
    "22.13-III": lambda k: k % 16 in (1, 9),
    "22.14-A": lambda k: k % 4 == 3,
    "22.14-B": lambda k: k % 16 in (5, 13),
    "22.15": lambda k: k % 8 in (2, 6),
}
for name, f in resid.items():
    res = []
    for k in range(4, 130):
        if not f(k):
            continue
        try:
            r = full(k, solver(name, k))
            res.append((k, "ok" if r is None else "FAIL:" + r[:50]))
        except AssertionError as e:
            res.append((k, "UNDEFINED(assert %s)" % (e,)))
        except Exception as e:
            res.append((k, "EXC " + repr(e)[:60]))
    print("==", name)
    # print all non-ok in k<=70, and first ok
    for k, s in res:
        if k <= 72 or s != "ok":
            print("  k=%d J=%d %s" % (k, 2 * k, s))
