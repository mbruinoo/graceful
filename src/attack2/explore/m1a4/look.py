import sys
from m1sat import solve
J=int(sys.argv[1]); tl=float(sys.argv[2]) if len(sys.argv)>2 else 60
st,sol,ob=solve(J,(0,1,2,3),tl=tl,minviol=True)
print(J,st,ob)
for (a,b,c,d,e) in sorted(sol):
    co=[a,a+b,c+b,c+d]
    bad=[k for k in range(4) if not (k*J<=co[k]<(k+1)*J)]
    print((a,b,c,d,e),'co',co,'L',d-e,'bad',bad)
