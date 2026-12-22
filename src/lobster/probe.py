# probe.py q K3,K4,K5 A B secs : inner words with K2 = a <= A, K6 = b <= B: which have an inner line for the cap rule, which have provably none
import sys,itertools
from multiprocessing import Pool
from ortools.sat.python import cp_model
import capsat
ST={}
class S0(cp_model.CpSolver):
    def Solve(self,M):
        r=super().Solve(M);capsat.LAST=self.StatusName(r);return r
capsat.cp_model.CpSolver=S0
def j(a):
    q,K,z,x,b,s=a;capsat.LAST='IMPOSSIBLE Z';r=capsat.solve(q,K,z,x,b,s);return x,b,z,capsat.LAST,r
if __name__=='__main__':
    q=tuple(map(int,sys.argv[1].split(',')));m=list(map(int,sys.argv[2].split(',')));A,B,s=int(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]);r=len(q)
    zs=[('x',i) for i in range(2,r,2) if i<r-1]+[('y',i) for i in range(1,r,2)]
    J=[(q,[0]+m+[0],z,a,b,s) for a in range(A+1) for b in range(B+1) for z in zs]
    with Pool(4) as P:
        for x,b,z,st,l in P.imap(j,J):
            if st!='IMPOSSIBLE Z':print(x,b,z,st,l or '')
