import sys
from osat import solve
J=int(sys.argv[1])
for st in [1,3,4]:
    r=solve(J,30,step=st); sol,obj,opt=r
    print(f"step {st}: regular={obj} opt={opt}: "+" ".join(f"{i}:{sol[i][0]}{sol[i][1]}" for i in sorted(sol)))
