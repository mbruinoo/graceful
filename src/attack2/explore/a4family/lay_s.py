# fully layered co-lengths (L_k in [(k-1)J, kJ-1]) with u1 = i, s same-side leaves, top leaves' L5 in [4J,5J-s-1]
import sys
from gmodel import solve, to_core
from check import hyp
def lay(md, V, J, s):
    for i, v in enumerate(V):
        md.Add(v["u1"] == i)
        for k in range(1, 4):
            md.Add(v["co"][k] >= k*J); md.Add(v["co"][k] <= k*J + J - 1)
if __name__ == "__main__":
    for J in range(int(sys.argv[1]), int(sys.argv[2])+1):
       row = []
       for s in range(J//2, J+1):
           r = solve(J, s, lay, secs=float(sys.argv[3]))
           row.append('%d:%s' % (s, r[0] if isinstance(r, str) else hyp(J, to_core(J, r)["core"])))
       print(J, ' '.join(row), flush=True)
