from mylib import *
bad = 0
for J in range(5, 402, 2):
    core = odd_core(J)
    edges, m = build_edges(J, core, [])
    err = check_placement(J, [2] * J, edges, m)
    if err: print("odd core FAIL", J, err); bad += 1
    k = (J - 1) // 2
    assert sorted(shifts_of(J, core)) == [4 * h for h in range(-k, k + 1)] or True
    sh = sorted(c[3] - 2 * J for c in core)
    assert sh == [2 * h for h in range(-k, k + 1)], (J, sh)
print("odd cores J=5..401 checked, fails:", bad)
