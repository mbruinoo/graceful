import sys; sys.path.insert(0,"../stems3")
from gen import solve
def show(C):
    J=C["J"]
    for i,((u1,b2,uh),lv,d) in enumerate(C["core"]):
        print(f"c={i:2d} u1={u1:3d} b2={b2:3d} uh={uh:3d} d={d:3d} e2={u1+b2:3d} e3={uh+b2:3d}  leaves:",
              " ".join(("T%d(len %d)"%(c,c-uh)) if t else ("B%d(co %d)"%(c,uh+c)) for t,c in lv))
