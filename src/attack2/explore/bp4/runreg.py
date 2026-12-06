import sys, json
from free import solve, show
J=int(sys.argv[1]); secs=float(sys.argv[2]); rw=[tuple(int(a) for a in s.split(":")) for s in sys.argv[3].split(",")]
r,dt=solve(J,secs,workers=int(sys.argv[4]),reward=rw)
print(dt)
if not isinstance(r,str):
    show(J,r[0],r[1]); print("obj",r[2])
    json.dump(dict(J=J,prs=r[0],Q=r[1]),open(f"reg_{J}.json","w"))
else: print(r)
