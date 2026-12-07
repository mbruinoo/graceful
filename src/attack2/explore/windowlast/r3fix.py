import sys; sys.dont_write_bytecode=True
from blk import solve, show, legstr
from ortools.sat.python import cp_model
def run(m,T,pieces=True,seed=0):
    K=2*m+1; k=6*m+1
    b=lambda j: set(range(j*K-m,j*K+m+1))
    A=b(1)|b(2)|b(4)
    fixed={}
    for i in range(-m,m+1):
        phi = i+m if i<=0 else i-m-1
        fixed[K+i]=4*K+phi
    def extra(M,isO,legs):
        for z in b(1)|b(4): M.Add(isO[z]==1)
        for (o,d,s),v in legs.items():
            if o in fixed and not (d==fixed[o] and s==1): M.Add(v==0)
    return solve(m,k,allowO=A,T=T,pieces=pieces,extra=extra,seed=seed)
if __name__=='__main__':
    for m in range(int(sys.argv[1]),int(sys.argv[2])+1):
        r=run(m,float(sys.argv[3]))
        print(m,6*m+1,r[1],r[2],flush=True)
        if r[0]: print(show(m,6*m+1,r[0])); print(legstr(r[0]),flush=True)
