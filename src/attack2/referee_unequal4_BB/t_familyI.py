from mylib import *
bad=0
for k in range(8, 205, 4):
    J, core = even_skeleton_familyI(k)
    edges, m = build_edges(J, core, [])
    err = check_placement(J, [2]*J, edges, m)
    if err: print("FAIL k", k, err); bad+=1
    S = set(range(-(J-1), J, 2)); S -= {-1,3}; S |= {0,2}
    assert sorted(c[3]-2*J for c in core)==sorted(S)
print("Family I skeleton cores k=8..204 step 4: fails", bad)
