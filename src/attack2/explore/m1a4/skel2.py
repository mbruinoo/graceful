import sys
from m1sat import solve
lay=tuple(int(c) for c in sys.argv[1]); Js=[int(x) for x in sys.argv[2].split(',')]; tl=float(sys.argv[3])
def ex(m,V):
    J=len(V['u1'])
    for i in range(J):
        m.Add(V['u1'][i]==i); m.Add(V['u3'][i]==2*J-1-i)
for J in Js:
    st,sol,_=solve(J,lay,tl=tl,extra=ex)
    print(lay,J,st,sol if sol and J<=14 else '',flush=True)
