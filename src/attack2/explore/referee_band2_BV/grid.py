"""Every (O, E) pair: full Lemma IC replay for O, E <= 30 (arms 1/3 and 2/4 alternating), beta = 1."""
from walk import simulate, Fail
bad = n = 0
for O in range(0, 31):
    for E in range(0, 31):
        s = [1 + 2 * (i % 2) for i in range(O)] + [2 + 2 * (i % 2) for i in range(E)]
        for arr in ("first", "last"):
            n += 1
            try:
                simulate(s, 1, arr)
            except Fail as e:
                bad += 1; print("FAIL", O, E, arr, e)
print("grid O,E <= 30: %d runs, %d fail" % (n, bad))
