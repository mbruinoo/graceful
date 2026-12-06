import sys
from m1sat import solve
Js=[int(x) for x in sys.argv[1].split(',')]; tl=float(sys.argv[2])
def ex(m,V):
    for i in range(len(V['u1'])): m.Add(V['f'][i]<V['b4'][i])
for J in Js:
    st,sol,_=solve(J,(),tl=tl,extra=ex); print('allbelow',J,st,sol if sol and J<=9 else '',flush=True)
