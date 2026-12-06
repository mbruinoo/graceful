import sys; sys.path.insert(0,"../stems3")
from gen import solve
from show import show
J=int(sys.argv[1]); s=int(sys.argv[2])
def extra(md,V,P):
    for i,v in enumerate(V):
        md.Add(v["u1"]==i); md.Add(v["b2"]==2*J-1-2*i)
r=solve(J,s,60,extra=extra,index="none")
print(r if not isinstance(r,dict) else ""); 
if isinstance(r,dict): show(r)
