import sys
from m1sat import solve
mode=sys.argv[1]; Js=[int(x) for x in sys.argv[2].split(',')]; tl=float(sys.argv[3])
def ex(m,V):
    J=len(V['u1'])
    for i in range(J):
        if mode=='A': m.Add(V['u1'][i]==i); m.Add(V['u3'][i]==J+i)
        if mode=='B': m.Add(V['u1'][i]==i); m.Add(V['u3'][i]==2*J-1-i)
        if mode=='C': m.Add(V['u1'][i]==i)   # layer 0 only, plus layer1 via lay
        if mode=='D': m.Add(V['u1'][i]==2*i if 2*i<2*J else 0)
for J in Js:
    lay=(1,) if mode=='C' else ()
    st,sol,_=solve(J,lay,tl=tl,extra=ex)
    print(mode,J,st,sol if sol and J<=12 else '',flush=True)
