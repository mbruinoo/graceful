from mylib import *
certs = load_even_certs("../explore/a4even/certs_A4even.jsonl")
print(sorted(certs))
bad = 0
for J, core in sorted(certs.items()):
    edges, m = build_edges(J, core, [])
    err = check_placement(J, [2] * J, edges, m)
    if err: print("FAIL", J, err); bad += 1
    sh = sorted(c[3] - 2 * J for c in core)
    # predicted skeleton shift set
    S = set(range(-(J - 1), J, 2)); S -= {-1, 3}; S |= {0, 2}
    if sh != sorted(S): print("shift set differs", J, sh); bad += 1
print("fails", bad)
