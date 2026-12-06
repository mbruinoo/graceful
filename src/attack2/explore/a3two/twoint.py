# e1=u1 in [0,J-1], e2 in [J,2J-1], e3 = [2J,2J+p-1] u [X, X+J-p-1] (stem i<p: 2J+i; else X+i-p)
import sys; sys.path.insert(0,"../stems3")
from gen import solve
from coord_core import ok
def ex(J,p):
    def extra(md,V,P):
        X=md.NewIntVar(2*J+p,5*J,"X")
        for i,v in enumerate(V):
            md.Add(v["u1"]<=J-1); md.Add(v["u1"]+v["b2"]>=J); md.Add(v["u1"]+v["b2"]<=2*J-1)
            if i<p: md.Add(v["uh"]+v["b2"]==2*J+i)
            else: md.Add(v["uh"]+v["b2"]==X+i-p)
    return extra
if __name__=="__main__":
  J=int(sys.argv[1]); secs=float(sys.argv[2])
  for s in eval(sys.argv[3]):
    row=[]
    for p in range(1,J):
        r=solve(J,s,secs,extra=ex(J,p),index="none")
        row.append((p,'ok' if isinstance(r,dict) and all(ok(r,M) for M in range(2,5)) else r))
    print(J,s,[x for x in row if x[1]!='INF'],flush=True)
