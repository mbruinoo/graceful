"""Referee A, supplies, Lemma 1 on real trees: sites with closure, removed pieces, windows, coins.
All figures are ratios to the bound claimed in Lemma 1 (C: the mean weight); at least 1 is wanted.
Own code. Usage: count.py [trees] [seed]"""
import sys,numpy as np
from collections import Counter,defaultdict
rng=np.random.default_rng(int(sys.argv[2]) if len(sys.argv)>2 else 1)
def tree(kind,n):
    par=[-1]
    if kind=='recursive':
        par+= [int(rng.integers(i)) for i in range(1,n)]
    elif kind=='scales':                       # hubs of sizes 4^j in a random skeleton, leaves + short legs
        J=int(rng.integers(3,8)); hubs=[0]
        while len(par)<n:
            h=int(hubs[rng.integers(len(hubs))]); v=len(par); par.append(h)
            for _ in range(int(rng.integers(0,4))): par.append(len(par)-1)
            c=len(par)-1; hubs.append(c); s=4**int(rng.integers(1,J+1))
            if rng.random()<4/s:
                for _ in range(s):
                    par.append(c)
                    if rng.random()<.4: par.append(len(par)-1)
    elif kind=='longpaths':                    # few leaf parents, long bare paths, big stars at some ends
        ends=[0]
        while len(par)<n:
            h=ends[rng.integers(len(ends))]; par.append(h)
            for _ in range(int(rng.integers(100,900))): par.append(len(par)-1)
            c=len(par)-1; ends.append(c)
            for _ in range(int(rng.integers(50,900))): par.append(c)
    elif kind=='stars':                        # hubs of middling size joined through degree-2 nodes
        d=int(rng.integers(3,300)); c=0
        while len(par)<n:
            for _ in range(d): par.append(c)
            par.append(int(rng.integers(max(0,c-50*d),c+1))); 
            for _ in range(int(rng.integers(0,2*d))): par.append(len(par)-1)
            c=len(par); par.append(c-1)
    return par
def run(kind,n,Dst,ns,nr):
    par=tree(kind,n); n=len(par); adj=[[] for _ in range(n)]
    for v in range(1,n): adj[v].append(par[v]); adj[par[v]].append(v)
    deg=[len(a) for a in adj]; L=sum(d==1 for d in deg); eta=min(L,n-L)/n*.9999
    site=[False]*n; near=[0]*n; todo=[v for v in range(n) if deg[v]>Dst]+[int(v) for v in rng.integers(n,size=ns)]
    while todo:
        v=todo.pop()
        if site[v]: continue
        site[v]=True
        for w in adj[v]:
            near[w]+=1
            if near[w]>=2 and not site[w]: todo.append(w)
    rem=[False]*n
    for v in rng.integers(n,size=nr):
        v=int(v); 
        if site[v]: continue
        rem[v]=True
        if rng.random()<.6:
            for w in adj[v][:6]:
                if not site[w]: rem[w]=True
    lam=sum(site)+sum(deg[v] for v in range(n) if rem[v])
    spoiled=sum(1 for v in range(n) if site[v] or rem[v] or any(rem[w] for w in adj[v]))
    mob=[not site[v] and not rem[v] for v in range(n)]
    d=[sum(mob[w] for w in adj[v]) for v in range(n)]
    con=[mob[v] and near[v]>0 for v in range(n)]; assert all(near[v]<=1 for v in range(n) if mob[v])
    tr=[any(rem[w] for w in adj[v]) for v in range(n)]
    ML=sum(mob[v] and deg[v]==1 and d[v]==1 for v in range(n)); SL=sum(mob[v] and deg[v]==1 and con[v] for v in range(n))
    W1=sum(d[v] for v in range(n) if con[v] and deg[v]>1); W3=sum(d[v] for v in range(n) if mob[v] and not con[v] and d[v]>=3)
    N1=sum(con[v] and deg[v]>1 and d[v]>=1 for v in range(n)); free=sum(mob[v] and not con[v] for v in range(n))
    assert ML<=3*(W1+W3)+2*lam+2 and ML>=N1-3*lam, (kind,ML,W1,W3,N1,lam)
    res=dict(kind=kind,n=n,lam=lam/(eta*n),spoil=spoiled/max(1,lam))
    if lam>eta*n/100: return res
    e=eta*n; d0=320/eta; free>=.9*e or sys.exit('free')
    X=[]; 
    if ML>=e/4:
        ty='III' if W1>=e/30 else 'I'; ok=(lambda v:con[v] and d[v]>=1 and deg[v]>1) if ty=='III' else (lambda v:mob[v] and not con[v] and d[v]>=3)
        Lv=[v for v in range(n) if mob[v] and deg[v]==1 and d[v]==1]
    else:
        ty='II'; ok=lambda v:mob[v] and not con[v] and d[v]>=2
        Lv=[v for v in range(n) if mob[v] and deg[v]==1 and con[v]]; assert len(Lv)>=.7*e
    X=[v for v in range(n) if ok(v)]; assert sum(d[v] for v in X)>=e/30
    col=[0]*n; order=[0]; seen=[False]*n; seen[0]=True
    for v in order:
        for w in adj[v]:
            if not seen[w]: seen[w]=True; col[w]=1-col[v]; order.append(w)
    cls=max((0,1),key=lambda c:sum(d[v] for v in X if col[v]==c)); X=[v for v in X if col[v]==cls]
    lp=[v for v in range(n) if any(deg[w]==1 for w in adj[v])]
    if len(lp)>=e/40:
        wk='leaf'; P=[v for v in lp if deg[v]<=d0 and mob[v] and not tr[v] and any(deg[w]==1 and mob[w] for w in adj[v])]
        c=max((0,1),key=lambda c:sum(col[v]==c for v in P)); win=[(v,next(w for w in adj[v] if deg[w]==1 and mob[w])) for v in P if col[v]==c]
        res['cand']=len(win)/e*250
    else:
        wk='path'; good=[deg[v]==2 and not any(deg[w]==1 for w in adj[v]) for v in range(n)]; done=[False]*n; win=[]
        for v in range(n):
            if good[v] and not done[v] and sum(good[w] for w in adj[v])<2:
                p=[v]; done[v]=True
                while True:
                    q=[w for w in adj[p[-1]] if good[w] and not done[w]]
                    if not q: break
                    p.append(q[0]); done[q[0]]=True
                for i in range(0,len(p)-5,6):
                    b=p[i:i+6]
                    if all(mob[w] for w in b) and not any(near[w] or tr[w] for w in b[1:5]): win.append(tuple(b[1:5]))
        res['cand']=len(win)/e/.09
    p=1/(2*d0); C={v for v in X if rng.random()<p}
    bad=C|{w for v in C for w in adj[v]}; win=[w for w in win if not any(v in bad for v in w)]
    wn={v for w in win for v in w}; nb=wn|{x for v in wn for x in adj[v]}
    assert not (C&nb) and all(w not in C for v in C for w in adj[v])
    assert all(mob[x] or (site[x] and wk=='leaf') for x in nb), 'neighbour of a window'
    owner={v:i for i,w in enumerate(win) for v in w}; assert all(owner.get(x,owner[v])==owner[v] for v in wn for x in adj[v])
    Ls=[v for v in Lv if v not in bad]
    res.update(type=ty,win=wk,C=p*sum(d[v] for v in X)/(eta*eta*n/50000),W=len(win)/(e/600 if wk=='leaf' else .05*e),
      Lbefore=len(Ls)/(e/10),Lafter_all_windows=sum(v not in nb for v in Ls)/(e/10),
      outer=max([deg[x] for w in win for v in w for x in adj[v] if x not in w],default=0) if wk=='path' else None)
    return res
if __name__=='__main__':
    T=int(sys.argv[1]) if len(sys.argv)>1 else 40; ag=defaultdict(list)
    for i in range(T):
        k=('recursive','scales','longpaths','stars')[i%4]; n=int(rng.integers(20000,120000)); D=int(rng.choice([20,60,250,1000]))
        r=run(k,n,D,int(rng.integers(0,n//2500)),int(rng.integers(0,n//5000)))
        ag[(k,r.get('type'),r.get('win'))].append(r)
    for key,rs in sorted(ag.items(),key=str):
        print(key,len(rs),'trees; spoiled/losses max %.2f'%max(r['spoil'] for r in rs),
          '; '.join('%s min %.2f'%(f,min(r[f] for r in rs)) for f in ('cand','C','W','Lbefore','Lafter_all_windows') if key[1]),
          'max outer degree %s'%max(r['outer'] for r in rs) if key[2]=='path' else '')
