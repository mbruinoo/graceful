import sys
from piece import solve_piece, debt_of
b=int(sys.argv[1]); e=int(sys.argv[2]); m=1
legs=[b,2,2,2]; Np=sum(legs); lo=m+1; hi=m+Np+e
st,r=solve_piece(legs,lo,hi,minimize=True,time=120)
if r:
    Ls={v for l in r for v in l}; gaps=sorted(set(range(lo,hi+1))-Ls)
    Ds=set(); 
    for l in r:
        p=0
        for v in l: Ds.add(abs(v-p)); p=v
    print(b,e,st,"debt",debt_of(r),"unused labels",gaps,"unused lengths",sorted(set(range(lo,hi+1))-Ds),"short",r[1:])
else: print(b,e,st)
