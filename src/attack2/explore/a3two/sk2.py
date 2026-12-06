import sys; sys.path.insert(0,"../stems3")
from gen import solve
from coord_core import ok
mode=sys.argv[1]
def extra(md,V,P):
    J=P["J"]
    for i,v in enumerate(V):
        md.Add(v["u1"]==i)
        if mode=="odd": md.Add(v["b2"]==2*J-1-2*i)
        if mode=="A4":
            r=[J-1,0]+[J-j for j in range(2,J)]
            md.Add(v["b2"]==J+r[i]-i)
Js=[int(x) for x in sys.argv[2].split(",")]
ss=sys.argv[3]
for J in Js:
    res=[]
    for s in eval(ss):
        r=solve(J,s,float(sys.argv[4]),extra=extra,index="none")
        res.append((s,'ok' if isinstance(r,dict) and all(ok(r,M) for M in range(2,5)) else r))
    print(J,res,flush=True)
