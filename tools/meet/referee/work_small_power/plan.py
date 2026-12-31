"""The plan of SMALL_POWER.md sections 3-4 (with DEPTH_LOG section 4), own code, simplified:
families = (height, c); shares by the formula theta = b + u.Gamma^-1 w (clipped); rounding greedy."""
import sys, random, numpy as np
from lemma import build

def run(adj,k,M,seed=1,mode='plan',few=40,grow=1.0):
    rng=random.Random(seed); n=len(adj)
    sets,par,dep,e,c,_=build(adj,k,rng); m=len(sets); sets=[list(S) for S in sets]
    col=[-1]*n; col[0]=0; q=[0]
    for v in q:
        for w in adj[v]:
            if col[w]<0: col[w]=1-col[v]; q.append(w)
    n0=[sum(col[v]==0 for v in S) for S in sets]; s=np.array([len(S) for S in sets],float)
    kids=[[] for _ in range(m)]; h=[0]*m
    for i in range(m-1,0,-1): kids[par[i]].append(i); h[par[i]]=max(h[par[i]],h[i]+1)
    U={0}
    while True:
        cnt={}
        for i in range(m):
            if i not in U: cnt[h[i],c[i]]=cnt.get((h[i],c[i]),0)+1
        new=[i for i in range(m) if i not in U and cnt[h[i],c[i]]<few]
        if not new: break
        U|=set(new)
    fam={}
    for i in range(m):
        if i not in U: fam.setdefault((h[i],c[i]),[]).append(i)
    fof={i:f for f,L in fam.items() for i in L}
    u=np.empty(m,object); mass=np.zeros(m)
    for f in sorted(fam):
        L=fam[f]; G=sorted(g for g in fam if g[0]<f[0]); rows=[]
        for v in L:
            part={g:None for g in G}
            for w in kids[v]:
                if w in fof:
                    o=np.outer(u[w],u[w]); g=fof[w]; part[g]=o if part[g] is None else part[g]+o
                    mass[v]+=s[w]+mass[w]
            row=[[1.,n0[v],s[v]-n0[v],e[v],c[v]]]
            for g in G:
                d=len(u[fam[g][0]]); iu=np.triu_indices(d)
                row.append(np.zeros(len(iu[0])) if part[g] is None else part[g][iu])
            rows.append(np.concatenate(row))
        V=np.array(rows); sc=np.abs(V).max(0); V=V[:,sc>0]/sc[sc>0]
        ev,P=np.linalg.eigh(V.T@V/len(L)); P=P[:,ev>ev.max()*1e-10]; ev=ev[ev>ev.max()*1e-10]
        for v,x in zip(L,V@P/np.sqrt(ev)): u[v]=x
    n1=float(sum(s[i]+0 for i in fof))
    famkids={f:sorted({fof[w] for v in L for w in kids[v] if w in fof}) for f,L in fam.items()}
    Mf={f:M*grow**max(f[0]-1,0) for f in fam}
    todo=[f for f in fam if famkids[f]]; order=[]
    while todo:
        ready=[f for f in todo if not any(f in famkids[g] for g in todo)]
        f=min(ready,key=lambda f:len(fam[f])/Mf[f]); order.append(f); todo.remove(f)
    def balanced(items,key):                    # order with small prefix discrepancy
        items=list(items); rng.shuffle(items)
        if len(items)<3: return items
        X=np.array([key(i) for i in items]); mean=X.mean(0); X=X-mean
        left=list(range(len(items))); z=np.zeros(X.shape[1]); out=[]
        while left:
            samp=left[-40:]; j=min(samp,key=lambda j:((z+X[j])**2).sum()); left.remove(j); z+=X[j]; out.append(items[j])
        return out
    class Sign:
        def __init__(s_): s_.z=0
        def __call__(s_,x):
            sg=1 if ((s_.z+x)**2).sum()<=((s_.z-x)**2).sum() else -1; s_.z=s_.z+sg*x; return sg
    lv=[dict(at=np.array([0]),w=np.array([0.]),below={})]; draft={f:[] for f in fam}
    top={}
    for v in U:
        for w in kids[v]:
            if w in fof: top.setdefault(fof[w],[]).append(w)
    for g,L in top.items():
        sg=Sign(); E={1:[],-1:[]}
        for w in L: E[sg(u[w])].append(w)
        for o in E: draft[g].append((0,0,o,balanced(E[o],lambda w:u[w])))
        lv[0]['w'][0]+=sum(s[w] for w in L); lv[0]['below'][g]=np.array([sum(mass[w] for w in L)])
    def clock():
        N=len(lv[-1]['at']); C=[None]*len(lv)
        for j in range(len(lv)-1,-1,-1):
            L=lv[j]; w=L['w']+sum(L['below'].values())
            if j+1<len(lv): w=w+np.add.reduceat(C[j+1],np.searchsorted(lv[j+1]['at'],L['at']))
            C[j]=w
        T=[np.array([0.,n1])]
        for j in range(1,len(lv)):
            up=np.searchsorted(lv[j]['at'],lv[j-1]['at']); bd=list(up)+[len(lv[j]['at'])]; t=[]
            for i in range(len(up)):
                cc=C[j][bd[i]:bd[i+1]]; cc=cc if cc.sum()>0 else np.ones(len(cc))
                t+=list(T[-1][i]+(T[-1][i+1]-T[-1][i])*np.append(0,np.cumsum(cc)[:-1])/cc.sum())
            T.append(np.array(t+[n1]))
        return T
    def times(f,T):
        for l,q_,o,L in draft[f]:
            for r,w in enumerate(L): yield T[l][q_]+(T[l][q_+1]-T[l][q_])*(r+.5)/len(L),o,w
    placed=[]; clipped=[0,0]
    for f in order:
        T=clock(); fine=T[-1]; tau=2*Mf[f]*n1/len(fam[f])
        cut=[]; start=[]
        for i in range(len(fine)-1):
            d=max(1,int((fine[i+1]-fine[i])/tau)); start.append(len(cut)); cut+=[fine[i]+(fine[i+1]-fine[i])*a/d for a in range(d)]
        for L in lv: L['at']=np.array(start)[L['at']]
        J=len(cut); cut=np.array(cut+[n1]); I={1:[[] for _ in range(J)],-1:[[] for _ in range(J)]}
        for t,o,v in times(f,T): I[o][min(np.searchsorted(cut,t,'right')-1,J-1)].append(v)
        side=lambda j:1 if j%2==0 else -1
        G=[]; th={}; x=None
        for j in range(J):
            g=(I[side(j)][j-1]+I[side(j)][j]) if j else I[1][0]; G.append(g)
            W=np.array([u[v] for v in g]).reshape(len(g),len(u[fam[f][0]]))
            if j==0: t=np.ones(len(g))
            else:
                b=(cut[j+1]-cut[j])/(cut[j+1]-cut[j-1])
                if mode=='half': t=np.full(len(g),.5)
                else:
                    w_=x-b*W.sum(0); t=b+W@np.linalg.lstsq(W.T@W,w_,rcond=1e-9)[0] if len(g) else np.zeros(0)
                    clipped[0]+=int(((t<0)|(t>1)).sum()); clipped[1]+=len(t); t=np.clip(t,0,1)
            x=W.T@t; th.update(zip(g,t))
        extra=I[-side(J-1)][J-1]; l=len(lv); own=np.zeros(J); below={g:np.zeros(J) for g in famkids[f]}
        for g in famkids[f]:
            z=0; sub={(j,o):[] for j in range(J) for o in (1,-1)}; lone=[]
            for j,grp in enumerate(G):
                ch=[(w,th[v]) for v in grp for w in kids[v] if fof.get(w)==g]; rng.shuffle(ch)
                for w,t in ch:
                    own[j]+=t*s[w]; below[g][j]+=t*mass[w]
                    if j: own[j-1]+=(1-t)*s[w]; below[g][j-1]+=(1-t)*mass[w]
                    r=c[w]*u[w]                   # c-weighted row, per lane
                    if j==0: y=1
                    else:
                        a=z+(1-t)*r; bb=z-t*r; y=1 if (t>1-1e-9 or (t>1e-9 and a@a<=bb@bb)) else 0; z=a if y else bb
                    if y and j==J-1: lone.append(w)
                    else: sub[j if y else j-1,side(j)].append(w)
            ex=[w for v in extra for w in kids[v] if fof.get(w)==g]
            for w in ex: own[J-1]+=s[w]; below[g][J-1]+=mass[w]
            sg=Sign()
            for w in balanced(lone+ex,lambda w:u[w]): sub[J-1,sg(u[w])].append(w)
            for (j,o),L in sub.items():
                if L: draft[g].append((l,j,o,balanced(L,lambda w:u[w])))
        for L in lv: L['below'].pop(f,None)
        lv.append(dict(at=np.arange(J),w=own,below=below))
        placed+=[(l,j,side(j),v) for j,g in enumerate(G) for v in g]+[(l,J-1,-side(J-1),v) for v in extra]
    T=clock()
    items=[(T[l][j],o,v) for l,j,o,v in placed]
    for f in fam:
        if not famkids[f]: items+=list(times(f,T))
    assert sorted(v for _,_,v in items)==sorted(fof)
    items.sort(key=lambda a:a[0])
    if mode=='flip': items=[(t,o*(-1)**dep[v],v) for t,o,v in items]
    lab=[None]*n; p=0; qq=n-1
    for i,o in [(i,1) for i in sorted(U)]+[(v,o) for _,o,v in items]:
        for v in sets[i]:
            if (col[v]==0)==(o>0): lab[v]=p; p+=1
            else: lab[v]=qq; qq-=1
    assert p==qq+1 and sorted(lab)==list(range(n))
    D=np.bincount([abs(lab[v]-lab[w]) for v in range(n) for w in adj[v] if v<w],minlength=n); assert D[0]==0
    err=int(np.abs(np.cumsum(D)-np.arange(n)).max())
    return err, dict(depth=max(dep),U=int(sum(s[i] for i in U)),fams=[(f,len(fam[f])) for f in order],clip='%d/%d'%tuple(clipped))

def path(n,rng):
    a=[[] for _ in range(n)]
    for i in range(1,n): a[i].append(i-1); a[i-1].append(i)
    return a
def uneven(np_,rng):
    a=[[]]
    def add(p): a.append([p]); a[p].append(len(a)-1); return len(a)-1
    for i in range(np_):
        v=0; big=rng.choice([1,1,1,9])
        for _ in range(rng.choice([40,40,400])):
            v=add(v)
            for _ in range(rng.randint(0,big)): add(v)
    return a
def star(n,rng):
    return [list(range(1,n))]+[[0] for _ in range(n-1)]

if __name__=="__main__":
    kind,size,k,M=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4])
    adj=dict(path=path,uneven=uneven,star=star)[kind](size,random.Random(5)); n=len(adj)
    for mode in ('plan','half','flip'):
        err,d=run(adj,k,M,mode=mode)
        print(kind,'n',n,'k',k,'M',M,mode,'error',err,'sqrt n %d'%n**.5,'depth',d['depth'],'U',d['U'],'clipped',d['clip'],d['fams'] if mode=='plan' else '',flush=True)
