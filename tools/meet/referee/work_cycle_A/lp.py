"""LP bound for C_k lines on a PATH-like tree (own code, referee cycle_A).
A line of a path is a set of cycles of pi on 1..N, each slot c in one cycle, parent p(c)=c+-pi(c)
(or 0), every slot x>=1 the parent of at most one c, slot 0 of at most R (R=2: v inside, R=1: v an end).
Minimise the total overflow of 'at most one child'.  Optimum > 0 PROVES no C_k line exists.
usage: lp.py k N [R]      column generation; k-cycles are closed walks (a walk with a repeat splits)."""
import sys, numpy as np, highspy
def solve(k,N,R=2,cap=None,tol=1e-7,want=False):
    cap = cap or [R]+[1]*N
    h=highspy.Highs(); h.setOptionValue("output_flag",False)
    inf=highspy.kHighsInf
    # rows 0..N-1 cover, rows N..2N image caps
    for c in range(N): h.addRow(1,1,0,[],[])
    for x in range(N+1): h.addRow(-inf,cap[x],0,[],[])
    for x in range(N+1): h.addCol(1.0,0,inf,1,[N+x],[-1.0])
    for c in range(1,N+1): h.addCol(0.0,0,inf,2,[c-1,N],[1.0,1.0])   # star: always feasible with overflow at 0
    C=np.arange(1,N+1)[:,None]; D=np.arange(1,N+1)[None,:]
    up=C+D; dn=C-D
    cols=set(); keep=[]
    while True:
        h.run(); s=h.getSolution(); du=np.array(s.row_dual)
        a=du[:N]; b=du[N:]
        wu=np.where(up<=N,-b[np.minimum(up,N)],np.inf); wd=np.where(dn>=0,-b[np.maximum(dn,0)],np.inf)
        w=np.minimum(wu,wd)-a[:,None]; sg=wu<=wd
        new=0
        dist=w.copy(); prev=[None]; best=[]
        for L in range(1,k+1):
            if L>1:
                t=dist[:,:,None]+w[None,:,:]; m=t.argmin(1); dist=np.take_along_axis(t,m[:,None,:],1)[:,0,:]; prev.append(m)
            dg=np.diag(dist)
            for i in np.where(dg<-tol)[0]:
                walk=[i]; e=i
                for l in range(L-1,0,-1):
                    e=prev[l][i,e]; walk.append(e)
                walk=walk[::-1]                      # i -> ... order of targets; walk[-1]==i is the start
                seq=walk
                # split to simple cycles
                st=[]; 
                for v in seq:
                    if v in st:
                        j=st.index(v); cyc=st[j:]; st=st[:j]; best.append(tuple(cyc))
                    st.append(v)
                best.append(tuple(st))
        for cyc in best:
            q=len(cyc); r=min(range(q),key=lambda j:cyc[j]); cyc=cyc[r:]+cyc[:r]
            key=[];cost=0;rows={}
            for j in range(q):
                c=cyc[j]; d=cyc[(j+1)%q]; p=(c+1+d+1) if sg[c,d] else c-d
                key.append((c+1,p)); cost+=w[c,d]
                rows[c]=1.0; rows[N+p]=rows.get(N+p,0)+1.0
            if cost<-tol and tuple(key) not in cols:
                cols.add(tuple(key)); new+=1
                h.addCol(0.0,0,inf,len(rows),list(rows),list(rows.values()))
        if not new: break
    v=h.getInfo().objective_function_value
    return (v,du) if want else v
if __name__=="__main__":
    k,N=int(sys.argv[1]),int(sys.argv[2]); R=int(sys.argv[3]) if len(sys.argv)>3 else 2
    print(k,N+1,"overflow",round(solve(k,N,R),5),flush=True)
