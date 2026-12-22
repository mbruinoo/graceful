"""Own certificate, own LP (growth_C).  ownlp.py k N out.txt [r]   (N = nodes - 1, r = largest number of children of slot 0, default 2)
Works in the dual: choose weights a[1..N] free, b[0..N] in [-1,0], maximise sum a + r b0 + sum b, one cut per closed walk
(with a chosen parent per slot) of at most k slots.  Cuts are found by a shortest-closed-walk search from each start slot.
Rounds to whole numbers and lowers a until every walk is <= 0 (integer test here; brute5.cpp re-tests by enumeration)."""
import sys,os,time,numpy as np,highspy
STOP=float(os.environ.get("STOP","inf"))   # stop as soon as a NO with this much surplus is in hand
k,N=int(sys.argv[1]),int(sys.argv[2]); out=sys.argv[3]; R=int(sys.argv[4]) if len(sys.argv)>4 else 2
c=np.arange(1,N+1); up=c[:,None]+c[None,:]; dn=c[:,None]-c[None,:]
def table(a,b,neg):
    U=np.where(up<=N,b[np.minimum(up,N)],neg); V=np.where(dn>=0,b[np.maximum(dn,0)],neg)
    return a[:,None]+np.maximum(U,V), np.where(U>=V,np.minimum(up,N),np.maximum(dn,0))
def layers(W,k):
    X=[W]; P=[None]
    for _ in range(k-1):
        Y=np.empty_like(W); Q=np.empty(W.shape,np.int32); A=X[-1]
        for d in range(N):
            t=A+W[:,d][None,:]; q=t.argmax(1); Q[:,d]=q; Y[:,d]=t[np.arange(N),q]
        X.append(Y); P.append(Q)
    return X,P
inf=highspy.kHighsInf; h=highspy.Highs(); h.setOptionValue("output_flag",False); h.setOptionValue("threads",1); h.setOptionValue("solver","ipm"); h.setOptionValue("run_crossover","off")
h.changeObjectiveSense(highspy.ObjSense.kMaximize)
for i in range(N): h.addCol(1.0,-20,20,0,[],[])
for x in range(N+1): h.addCol(float(R) if x==0 else 1.0,-1,0,0,[],[])
seen=set(); best=(-1e9,None); t0=time.time()
def cuts(a,b):
    W,P=table(a,b,-1e6); X,Q=layers(W,k); new=0; worst=0
    for L in range(1,k+1):
        dg=np.diag(X[L-1]); worst=max(worst,dg.max()/L)
        for s in np.where(dg>1e-7)[0]:
            w=[s]; e=s
            for l in range(L-1,0,-1): e=Q[l][s,e]; w.append(e)
            w=[w[0]]+w[1:][::-1]                        # s, then the slots in order
            # split at repeats into simple loops, keep the heavy ones
            st=[]; parts=[]
            for v in w:
                if v in st: j=st.index(v); parts.append(st[j:]); st=st[:j]
                st.append(v)
            parts.append(st)
            for z in parts:
                pr=[(int(x),int(P[x,z[(i+1)%len(z)]])) for i,x in enumerate(z)]
                if sum(a[x]+b[p] for x,p in pr)<1e-7: continue
                key=tuple(sorted(pr))
                if key in seen: continue
                seen.add(key); new+=1; row={}
                for x,p in pr: row[x]=row.get(x,0)+1.; row[N+p]=row.get(N+p,0)+1.
                h.addRow(-inf,0.,len(row),list(row),list(row.values()))
    return new,worst
val=lambda a,b:a.sum()+R*b[0]+b[1:].sum()
it=0
while True:
    it+=1; h.run(); s=np.array(h.getSolution().col_value); a=s[:N]; b=np.clip(s[N:],-1,0); hi=h.getInfo().objective_function_value
    n,w=cuts(a,b); lo=val(a,b)-N*w
    if lo>best[0]: best=(lo,(a-w,b))
    if best[1] is not None: 
        a2=.4*a+.6*best[1][0]; b2=.4*b+.6*best[1][1]; m,w=cuts(a2,b2); n+=m; lo=val(a2,b2)-N*w
        if lo>best[0]: best=(lo,(a2-w,b2))
    if it%10==0: print(f"  it {it} [{best[0]:.5f},{hi:.5f}] cuts {len(seen)} {time.time()-t0:.0f}s",flush=True)
    if best[0]>STOP or n==0 or hi<1e-5 or (best[0]>0 and hi-best[0]<.05*hi): break
print(f"bound {k}, {N+1} nodes, r={R}: least number of children too many in [{max(0,best[0]):.5f}, {hi:.5f}]  {time.time()-t0:.0f}s",flush=True)
if best[0]>1e-4 and out!="-":
    S=10**6; b=np.clip(np.rint(best[1][1]*S),-S,0).astype(np.int64); a=np.floor(best[1][0]*S).astype(np.int64)
    while True:
        W,_=table(a,b,-10**12); X,_=layers(W,k); w=max(-(-int(np.diag(X[L]).max())//(L+1)) for L in range(k))
        if w<=0: break
        a-=w
    print("  whole-number total",int(a.sum()+R*b[0]+b[1:].sum()),"/",S)
    open(out,"w").write(f"{k} {N} {S}\n{' '.join(map(str,a))}\n{' '.join(map(str,b))}\n")
