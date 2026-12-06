# skeleton u1 = c, b2 = 2J-1-2c (edges 1,2 layered: co-lengths c and 2J-1-c); rest free. s given.
import sys, json; sys.path.insert(0,"../stems3")
from gen import solve
from coord_core import ok
def extra(md,V,P):
    J=P["J"]
    for i,v in enumerate(V):
        md.Add(v["u1"]==i); md.Add(v["b2"]==2*J-1-2*i)
if __name__=="__main__":
    secs=float(sys.argv[2]); out=open(sys.argv[4],"a")
    for J in eval(sys.argv[1]):
        for s in eval(sys.argv[3]):
            r=solve(J,s,secs,extra=extra,index="none")
            good=isinstance(r,dict) and all(ok(r,M) for M in range(2,8))
            print(J,s,'ok' if good else r,flush=True)
            if good: out.write(json.dumps(r)+"\n"); out.flush(); break
