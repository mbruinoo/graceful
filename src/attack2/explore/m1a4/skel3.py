import sys
from m1sat import solve
mode=sys.argv[1]; Js=[int(x) for x in sys.argv[2].split(',')]; tl=float(sys.argv[3])
def ex(m,V):
    J=len(V['u1'])
    for i in range(J):
        m.Add(V['u1'][i]==i); m.Add(V['u3'][i]==2*J-1-i)
        b2,b4,f=V['b2'][i],V['b4'][i],V['f'][i]
        if mode=='1': m.Add(b4==b2+J)
        if mode=='2': m.Add(b4==b2+i+1)
        if mode=='3': m.Add(b4==b2+J-i)
        if mode=='4': m.Add(f==b4-(i+1))
        if mode=='5': m.Add(f==b4-(J-i))
        if mode=='6': m.Add(f==b4+(i+1)-J)  # placeholder signed
for J in Js:
    st,sol,_=solve(J,(),tl=tl,extra=ex)
    print(mode,J,st,sol if sol and J<=12 else '',flush=True)
