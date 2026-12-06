# tmpl1.py: J = 2k+1, k = 3 mod 4.  Fix the prefix seen in the J = 31 solution:
#   (1,2) -> shift 5, (6,8) -> -6, chain (7+2i, 10+2i) shift k-4i (i < (k+1)/2), carry (k+8, 2k+8) -> -(k-1);
# then solve the rest maximising mirror adjacency.
import sys, json
from free import solve, show
from view import show as vshow
J = int(sys.argv[1]); k = (J - 1) // 2; secs = float(sys.argv[2])
fix = [(1, 2, 5), (6, 8, -6)] + [(7 + 2 * i, 10 + 2 * i, k - 4 * i) for i in range((k + 1) // 2)] + [(k + 8, 2 * k + 8, -(k - 1))]
rw = [tuple(int(a) for a in s.split(":")) for s in sys.argv[3].split(",")] if len(sys.argv) > 3 else []
r, dt = solve(J, secs, workers=int(sys.argv[4]) if len(sys.argv) > 4 else 4, reward=rw, fix=fix)
print(J, dt)
if isinstance(r, str): print(r)
else:
    vshow(r[0], r[1]); print("obj", r[2])
    json.dump(dict(J=J, prs=r[0], Q=r[1]), open(f"t1_{J}.json", "w"))
