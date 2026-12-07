import sys; sys.dont_write_bytecode=True
from blk import solve
# enumerate outer sets of the form [m+1,A] u [C,C+L-1] (A-m+L = k), keep the solver-feasible ones
m=int(sys.argv[1]); k=int(sys.argv[2]) if len(sys.argv)>2 and sys.argv[2]!='-' else 6*m+1
T=float(sys.argv[3]) if len(sys.argv)>3 else 20
top=m+2*k; Sall=sum(range(m+1,top+1))
res=[]
AL=int(sys.argv[4]) if len(sys.argv)>4 else m+1; AH=int(sys.argv[5]) if len(sys.argv)>5 else top
for A in range(AL,AH+1):
    n1=A-m; L=k-n1
    if L<0: continue
    for C in range(A+2, top-L+2):
        if L==0 and C>A+2: break
        O=set(range(m+1,A+1))|set(range(C,C+L))
        if max(O)>top: continue
        X=Sall-3*sum(O)
        if X%2 or X>0: continue
        r=solve(m,k,allowO=O,forceO=O,T=T,workers=4)
        if r[1]!='INFEASIBLE':
            res.append((A,C,L,r[1],-X//2)); print(A,C,L,r[1],'D=',-X//2,flush=True)
print('done',m,k,len(res))
