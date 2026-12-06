import sys; sys.path.insert(0,"../stems3")
from gen import solve
from show import show
J=int(sys.argv[1]); s=int(sys.argv[2])
def extra(md,V,P):
    for i,v in enumerate(V):
        md.Add(v["u1"]<=J-1); md.Add(v["u1"]+v["b2"]>=J); md.Add(v["u1"]+v["b2"]<=2*J-1)
r=solve(J,s,float(sys.argv[3]),extra=extra,index="delta")
if isinstance(r,dict):
    C=sorted(r["core"],key=lambda p:p[0][2]+p[0][1]); r["core"]=C; show(r)
else: print(r)
