# Does F(beta,1,k) have a graceful labelling in which all k arm leaves are removable (Lemma LR)?
import sys, itertools
def tree(beta,k):
    E=[];v=1
    for _ in range(beta): E.append((0,v)); v+=1
    arms=[];leaves=[]
    for _ in range(k):
        u=v; E.append((0,u)); v+=1; E.append((u,v)); arms.append(u); leaves.append(v); v+=1
    return v,E,arms,leaves
def gl(n,E):
    m=n-1; lab=[-1]*n; usedL=[0]*(m+1); usedD=[0]*(m+1)
    # order vertices BFS
    order=[0]; nb=[[] for _ in range(n)]
    for a,b in E: nb[a].append(b); nb[b].append(a)
    for x in order:
        for y in nb[x]:
            if y not in order: order.append(y)
    par={0:None}
    for x in order:
        for y in nb[x]:
            if y not in par: par[y]=x
    def rec(i):
        if i==n: yield list(lab); return
        v=order[i]; p=par[v]
        for L in range(m+1):
            if usedL[L]: continue
            if p is not None:
                d=abs(L-lab[p])
                if d==0 or usedD[d]: continue
            lab[v]=L; usedL[L]=1
            if p is not None: usedD[d]=1
            yield from rec(i+1)
            lab[v]=-1; usedL[L]=0
            if p is not None: usedD[d]=0
    yield from rec(0)
def removable(lab,E,v):
    for a,b in E:
        if v in (a,b): r=abs(lab[a]-lab[b])
    for a,b in E:
        lo,hi=sorted((lab[a],lab[b]))
        if (lo<lab[v]<hi)!=(hi-lo>r): return False
    return True
for beta in range(0,4):
    for k in range(2,5):
        n,E,arms,leaves=tree(beta,k)
        if n>13: continue
        cnt=0;tot=0;best=0
        for lab in gl(n,E):
            tot+=1; c=sum(removable(lab,E,v) for v in leaves); best=max(best,c)
            if c==k: cnt+=1
        print(f'beta={beta} k={k} n={n}: labellings {tot}, all-arm-leaves-removable {cnt}, max removable arm leaves {best}')
