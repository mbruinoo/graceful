import sys; sys.path.insert(0,"../stems3")
from gen import solve
from coord_core import ok
mode=sys.argv[1]
def extra(md,V,P):
    J=P["J"]
    for i,v in enumerate(V):
        md.Add(v["u1"]==i)
        if "L2" in mode:
            md.Add(v["u1"]+v["b2"]>=J); md.Add(v["u1"]+v["b2"]<=2*J-1)
for J in range(int(sys.argv[2]),int(sys.argv[3])+1):
    res=[]
    for s in range(3,2*J+1):
        r=solve(J,s,float(sys.argv[4]),extra=extra,index="none")
        res.append((s,'ok' if isinstance(r,dict) and all(ok(r,M) for M in range(2,5)) else r))
    print(J,res,flush=True)
