"""Packing LP. A line of a path (v inside) with all cycles of pi of length <= k is a cover of 1..N by signed
cycles x1->x2->..: bracket of x_i has length x_{i+1}, far end p_i = x_i +- x_{i+1} in 0..N; every x once,
every slot 1..N the far end at most cap times, slot 0 at most v0 times.
We minimise the total overflow of the far-end caps over FRACTIONAL covers (column generation; pricing = min
closed walk of length j <= k by min-plus products). overflow > 0  =>  no such line (rigorous up to LP rounding).
usage: fluid.py k v0 cap N1 N2 ..."""
import sys, numpy as np
from scipy.optimize import linprog
from scipy.sparse import csc_matrix
def solve(N,k,v0,cap=1,eps=1e-7,verbose=False):
    X=np.arange(1,N+1)
    Pp=X[:,None]+X[None,:]; Pm=X[:,None]-X[None,:]
    cols=[];seen=set()
    def add(cyc,ps):
        # rotate to canonical
        L=len(cyc); r=min(range(L),key=lambda i:cyc[i]); key=tuple(cyc[r:]+cyc[:r])+tuple(ps[r:]+ps[:r])
        if key in seen: return False
        seen.add(key); cols.append((cyc,ps)); return True
    for x in range(1,N+1): add([x],[0])
    while True:
        # vars: cycles, overflow o_q (q=0..N)
        r=[];c=[];d=[]; n=len(cols)
        ru=[];cu=[];du=[]
        for j,(cy,ps) in enumerate(cols):
            for x in cy: r.append(x-1);c.append(j);d.append(1.)
            for q in ps: ru.append(q);cu.append(j);du.append(1.)
        for q in range(N+1): ru.append(q);cu.append(n+q);du.append(-1.)
        A=csc_matrix((d,(r,c)),shape=(N,n+N+1)); U=csc_matrix((du,(ru,cu)),shape=(N+1,n+N+1))
        ub=np.full(N+1,float(cap)); ub[0]=v0
        res=linprog(np.r_[np.zeros(n),np.ones(N+1)],A_ub=U,b_ub=ub,A_eq=A,b_eq=np.ones(N),method='highs')
        if res.fun<1e-9: return res.fun,None,res,cols
        h=res.eqlin.marginals; g=res.ineqlin.marginals  # reduced cost = -(sum h(x)+sum g(p))
        W=np.full((N,N),np.inf); S=np.zeros((N,N),int)
        ok=Pp<=N; W[ok]=-g[np.where(ok,Pp,0)][ok]; S[ok]=Pp[ok]
        ok=Pm>=0; v=np.full((N,N),np.inf); v[ok]=-g[np.where(ok,Pm,0)][ok]
        b=v<W; W[b]=v[b]; S[b]=Pm[b]
        W=W-h[:,None]
        D=[None,W]; B=[None,None]; new=0
        for j in range(1,k+1):
            if j>1:
                M=np.empty((N,N)); T=np.empty((N,N),int)
                for i in range(N):
                    Z=D[j-1][i][:,None]+W; T[i]=Z.argmin(0); M[i]=Z[T[i],X-1]
                D.append(M);B.append(T)
            dg=np.diag(D[j])
            for s in np.argsort(dg)[:3*N]:
                if dg[s]>-eps: break
                cy=[s];jj=j;e=s
                while jj>1: e=B[jj][s][e];cy.append(e);jj-=1
                cy=[cy[0]]+cy[1:][::-1]
                if len(set(cy))<len(cy): continue
                ps=[int(S[cy[i],cy[(i+1)%j]]) for i in range(j)]
                new+=add([int(x)+1 for x in cy],ps)
        if not new: return res.fun,(h,g),res,cols
if __name__=="__main__":
    k,v0,cap=map(int,sys.argv[1:4])
    for N in map(int,sys.argv[4:]):
        f,_,_,_=solve(N,k,v0,cap); print("k",k,"v0",v0,"cap",cap,"N",N,"n",N+1,"overflow",round(f,5),"per slot",round(f/N,6),flush=True)
