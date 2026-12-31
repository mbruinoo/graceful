"""Section 4 numbering for root + m equal hubs with k leaves each (hubs: a top family F; leaves: child family G).
mode 'cross': in the last stretch every leaf goes to the end OPPOSITE its hub (all stated rows stay exact).
mode 'half' : in the last stretch each hub's leaves are split between the two ends (control; needs rows by parent end)."""
import sys
def run(m,k,M,mode):
    J=m//(2*M); assert J*2*M==m
    g=[[] for _ in range(J)]           # (end of group)
    sizes=[M]+[2*M]*(J-1)
    extra=M
    assert sum(sizes)+extra==m
    share=[1.0]+[0.5]*(J-1)
    x=[share[j]*sizes[j] for j in range(J)]
    for j in range(1,J): assert abs((1-share[j])*sizes[j]-x[j-1])<1e-9   # shares exact
    # planned stretch lengths
    L=[2*x[j]+2*x[j]*k for j in range(J-1)]+[x[J-1]+extra+(x[J-1]+extra)*k]
    tau=[0]
    for l in L: tau.append(tau[-1]+l)
    items=[]   # (time, order, end, node, parent)
    nid=1; hubs=[]
    end=lambda j:j%2                    # 0 low, 1 high
    for j in range(J):
        for i in range(sizes[j]):
            hubs.append((nid,j,end(j),share[j])); items.append((tau[j],nid,end(j),nid,0)); nid+=1
    s=end(J-1)
    for i in range(extra):
        hubs.append((nid,J-1,1-s,None)); items.append((tau[J-1],nid,1-s,nid,0)); nid+=1
    # leaves: per stretch and end, list of parents
    box=[[[],[]] for _ in range(J)]
    for h,j,e,th in hubs:
        if th is None:   # extra: all in last stretch
            fwd,back=k,0
        else:
            fwd=int(k*th); back=k-fwd
        if back: box[j-1][1-e]+=[h]*back
        if j<J-1: box[j][1-e]+=[h]*fwd
        else:
            if mode=='cross': box[j][1-e]+=[h]*fwd
            else: box[j][1-e]+=[h]*(fwd//2); box[j][e]+=[h]*(fwd-fwd//2)
    for j in range(J):
        assert len(box[j][0])==len(box[j][1]), (j,len(box[j][0]),len(box[j][1]))  # both ends equal
        for e in (0,1):
            n_=len(box[j][e])
            for r,p in enumerate(box[j][e]):
                items.append((tau[j]+L[j]*(r+0.5)/n_, nid, e, nid, p)); nid+=1
    n=nid; num={0:0}; lo,hi=1,n-1
    for t,_,e,v,p in sorted(items):
        if e==0: num[v]=lo; lo+=1
        else: num[v]=hi; hi-=1
    assert sorted(num.values())==list(range(n))
    lens=sorted(abs(num[v]-num[p]) for _,_,_,v,p in items)
    return n, max(abs(l-(i+1)) for i,l in enumerate(lens))
for m,k,M in [(400,100,20),(400,500,20),(400,2000,20),(1600,500,20),(100,5000,5)]:
    for mode in ('cross','half'):
        n,err=run(m,k,M,mode); print(f"m={m} k={k} M={M} {mode:5s} n={n} error={err}  Mk={M*k}")
