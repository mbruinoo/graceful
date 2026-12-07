import sys
from piece import solve_piece
b=int(sys.argv[1]); m=1; legs=[b,2,2,2]; Np=sum(legs); lo=m+1; hi=m+Np+1
ok=[]
for g in range(lo,hi+1):
    F=set(range(lo,hi+1))-{g}
    st,r=solve_piece(legs,lo,hi,L=F,D=F,time=60)
    if r: ok.append(g)
    elif st!="INFEASIBLE": ok.append(f"?{g}")
print(b,"frame",lo,hi,"feasible leaf positions g:",ok)
