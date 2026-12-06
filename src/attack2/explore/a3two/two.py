# two-class design, J = 2k, s = J: e1 = u1 in [0,J-1], e2 in [J,2J-1];
# lower stems i<k: e3 in [4k,5k-1], two bottom leaves (stem 0: bottom+top);
# upper stems i>=k: e3 in [7k-1,8k-2], two top leaves (stem k: bottom+top).
import sys; sys.path.insert(0,"../stems3")
from gen import solve
from coord_core import ok
from show import show
def extra_for(J, opts):
    k=J//2
    def extra(md,V,P):
        for i,v in enumerate(V):
            md.Add(v["u1"]+v["b2"]>=J); md.Add(v["u1"]+v["b2"]<=2*J-1)
            e3=v["uh"]+v["b2"]
            if i<k:
                md.Add(e3>=4*k); md.Add(e3<=5*k-1)
                md.Add(v["x"][0]==0); md.Add(v["x"][1]==(1 if i==0 else 0))
            else:
                md.Add(e3>=7*k-1); md.Add(e3<=8*k-2)
                md.Add(v["x"][0]==(0 if i==k else 1)); md.Add(v["x"][1]==1)
            if "u1c" in opts: md.Add(v["u1"]==i)
    return extra
if __name__=="__main__":
    opts=sys.argv[3] if len(sys.argv)>3 else ""
    for J in [int(x) for x in sys.argv[1].split(",")]:
        r=solve(J,J,float(sys.argv[2]),extra=extra_for(J,opts),index="none")
        print(J, 'ok' if isinstance(r,dict) and all(ok(r,M) for M in range(2,5)) else r, flush=True)
        if isinstance(r,dict) and J<=12: show(r)
