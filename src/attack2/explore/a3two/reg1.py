import sys; sys.path.insert(0,"../stems3")
from gen import model
from show import show
from ortools.sat.python import cp_model
J=int(sys.argv[1]); s=int(sys.argv[2]); secs=float(sys.argv[3])
def extra(md,V,P):
    reg=[]
    for i,v in enumerate(V):
        md.Add(v["u1"]==i); md.Add(v["b2"]==2*J-1-2*i)
    for i in range(1,J-1):
        b=md.NewBoolVar("")
        md.Add(V[i+1]["uh"]-V[i]["uh"]==V[i]["uh"]-V[i-1]["uh"]).OnlyEnforceIf(b)
        b2=md.NewBoolVar("")
        md.Add(V[i+1]["uh"]-V[i]["uh"]==V[i]["uh"]-V[i-1]["uh"]).OnlyEnforceIf(b2)
        reg.append(b)
    md.Maximize(sum(reg))
md,V=model(J,s,extra,"none")
S=cp_model.CpSolver(); S.parameters.max_time_in_seconds=secs; S.parameters.num_workers=4
r=S.Solve(md); print(S.StatusName(r), S.ObjectiveValue(), S.BestObjectiveBound())
C=dict(J=J,core=[])
for v in V:
    lv=[[True,S.Value(v["ut"][l])] if S.Value(v["x"][l]) else [False,S.Value(v["bt"][l])] for l in range(2)]
    C["core"].append([[S.Value(v["u1"]),S.Value(v["b2"]),S.Value(v["uh"])],lv,S.Value(v["d"])])
show(C)
