# smoke test: d = 0 and d = constant (core rows) reproduce Lemma 22.1 placements; shifts of each source.
from lib import *
srcs = {}
for J in range(5, 30, 2): srcs[("odd", J)] = core_odd(J)
for J in (8, 16, 28, 34, 54, 70, 78, 92):
    C = core_even(J)
    if C: srcs[("even", J)] = C
for J, C in stored("stems3/certs_A4.jsonl").items(): srcs[("q1", J)] = C
for J, C in stored("a4even/certs_A4even.jsonl").items(): srcs[("ev80", J)] = C
bad = 0
for key, C in srcs.items():
    J = C["J"]
    for R in (0, 1, 3):
        r = deal(C, assign=concat([core_row(C)] * R))
        res = check(J, 4, [C["q"] + R] * J, r[0], r[1])
        if res is not True: bad += 1; print(key, R, res)
print(len(srcs), "cores, bad", bad)
for key in [("odd", 5), ("odd", 7), ("even", 16), ("even", 28), ("q1", 3), ("q1", 4), ("q1", 6), ("ev80", 14), ("ev80", 8)]:
    if key in srcs: print(key, srcs[key]["src"], geom(srcs[key]), sorted(shifts(srcs[key])))
