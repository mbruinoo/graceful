"""Faster LP bound, with a certified two-sided answer (own code, referee cycle_A).
usage: lp2.py k N mode seconds     mode = exact (slots 1..N, slot 0 takes 2) | fuzzy (N bins of the continuum)
fuzzy: slot c in bin i, length in bin j: parent c+d in bin i+j-1 or i+j, c-d in bin i-j or i-j+1 -- whichever is
better for the line.  A positive fuzzy optimum therefore proves 'no C_k line' for ALL long enough paths.
prints lower and upper bound of the least overflow, divided by N in the last two columns."""
import sys,time,ctypes,os,numpy as np,highspy
lib=ctypes.CDLL(os.path.join(os.path.dirname(os.path.abspath(__file__)),"price.so"))
def arcs(N,mode):
    c=np.arange(1,N+1)[:,None]; d=np.arange(1,N+1)[None,:]
    if mode=="exact": o=[np.where(c+d<=N,c+d,-1),np.where(c-d>=0,c-d,-1)]
    else: o=[np.where(c+d-1<=N,c+d-1,-1),np.where(c+d<=N,c+d,-1),np.where(c-d>=1,c-d,-1),np.where(c-d+1>=1,c-d+1,-1)]
    return np.stack([np.broadcast_to(x,(N,N)) for x in o])
def weights(O,a,b):
    bb=np.append(-b,1e6)                    # index -1 = forbidden
    V=bb[O]; g=V.argmin(0); w=np.take_along_axis(V,g[None],0)[0]-a[:,None]
    return w,np.take_along_axis(O,g[None],0)[0]
def price(k,w):
    N=len(w); w=np.ascontiguousarray(w,dtype=np.float64); val=np.zeros(k*N); wk=np.zeros(k*N*k,dtype=np.int32)
    lib.price(N,k,w.ctypes.data_as(ctypes.c_void_p),val.ctypes.data_as(ctypes.c_void_p),wk.ctypes.data_as(ctypes.c_void_p))
    return val.reshape(k,N),wk.reshape(k,N,k)
def bound(k,O,a,b,cap):
    """valid lower bound from any a and any b in [-1,0]: shift a by the worst mean cycle cost"""
    w,_=weights(O,a,b); val,_=price(k,w); r=min(val[L-1].min()/L for L in range(1,k+1))
    return a.sum()+(b*cap).sum()+len(a)*min(r,0) - 1e-6*len(a)
def solve(k,N,mode,secs,start=None):
    t0=time.time(); O=arcs(N,mode)
    cap=np.ones(N+1); cap[0]=2 if mode=="exact" else 0
    cols={}; lo=-1e9; hi=1e9; bestd=None
    h=highspy.Highs(); h.setOptionValue("output_flag",False); h.setOptionValue("threads",1)
    h.setOptionValue("solver","ipm"); h.setOptionValue("run_crossover","off")
    inf=highspy.kHighsInf
    for c in range(N): h.addRow(1,1,0,[],[])
    for x in range(N+1): h.addRow(-inf,cap[x],0,[],[])
    for x in range(N+1): h.addCol(1.0,0,inf,1,[N+x],[-1.0])
    for c in range(N): h.addCol(1.0,0,inf,1,[c],[1.0])
    def add(a,b):
        w,P=weights(O,a,b); val,wk=price(k,w); r=min(val[L-1].min()/L for L in range(1,k+1)); n=0
        for L in range(1,k+1):
            for i in np.where(val[L-1]<-1e-7)[0]:
                st=[]; seq=[int(x) for x in wk[L-1,i,:L]]; parts=[]
                for v in seq:
                    if v in st: j=st.index(v); parts.append(st[j:]); st=st[:j]
                    st.append(v)
                parts.append(st)
                for cy in parts:
                    q=len(cy); m=cy.index(min(cy)); cy=cy[m:]+cy[:m]
                    pr=[(c,int(P[c,cy[(j+1)%q]])) for j,c in enumerate(cy)]
                    if sum(w[c,cy[(j+1)%q]] for j,c in enumerate(cy))>-1e-7 or tuple(pr) in cols: continue
                    cols[tuple(pr)]=1; n+=1; rows={}
                    for c,p in pr: rows[c]=1.0; rows[N+p]=rows.get(N+p,0)+1.0
                    h.addCol(0.0,0,inf,len(rows),list(rows),list(rows.values()))
        lb=a.sum()+(b*cap).sum()+N*min(r,0)-1e-6*N
        return n,lb
    if start is not None:
        for s in np.linspace(.9,1.1,5): n,lb=add(start[0]*s,start[1]*s); 
        bestd=start
    it=0; ca=cb=None
    while time.time()-t0<secs:
        it+=1; h.run(); s=h.getSolution(); du=np.array(s.row_dual); a=du[:N]; b=np.clip(du[N:],-1,0)
        hi=h.getInfo().objective_function_value
        if hi<1e-5: lo=max(lo,0); break
        n,lb=add(a,b)
        if lb>lo: lo=lb; bestd=(a.copy(),b.copy())
        if ca is not None:                        # also price at a point near the best dual so far
            m,lb=add(.3*a+.7*bestd[0],.3*b+.7*bestd[1])
            if lb>lo: lo=lb; bestd=(.3*a+.7*bestd[0],.3*b+.7*bestd[1])
            n+=m
        ca=a
        if hi-lo<max(.03*hi,1e-4) or n==0: break
    return max(lo,0),hi,bestd,it,len(cols),time.time()-t0
if __name__=="__main__":
    k,N,mode,secs=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3],float(sys.argv[4])
    lo,hi,d,it,nc,t=solve(k,N,mode,secs)
    print(f"k={k} N={N} {mode:5s} overflow in [{lo:.4f},{hi:.4f}]  per slot [{lo/N:.5f},{hi/N:.5f}]  it={it} cols={nc} {t:.0f}s",flush=True)
    if len(sys.argv)>5 and d is not None: np.savez(sys.argv[5],a=d[0],b=d[1])
