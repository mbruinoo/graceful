# Reader B, section 6.4 and count (C): the outer opening up to T on random trees, with L=10 and small spacing.
# W is taken from its definition (two cumulative sums over all prescribed places and sums), then compared with the two bounds.
import random, numpy as np
random.seed(11);L=10;Q0=3*L*L
def tree(kind,m):
    ch=[[]];op=[0]
    while len(ch)-1<m:
        v=op.pop(random.randrange(len(op)) if kind!='comb' else -1)
        r=m if kind=='star' else random.choice((2,2,2,3,7)) if kind=='mixed' else 2
        for _ in range(r): ch[v].append(len(ch));op.append(len(ch));ch.append([])
    return ch
def run(kind,m,share):
    ch=tree(kind,m);m=len(ch)-1;Lam=60000;order=[0];no={0:0};leaf=[]
    for v in order:
        for c in ch[v]:
            if ch[c]: no[c]=len(order);order.append(c)
    co={v:2*Lam*i for v,i in no.items()};j=0
    for v in order:
        for c in ch[v]:
            if not ch[c]: j+=1;co[c]=Lam*(2*no[v]+2*j+1);leaf.append(c)
    moved=leaf[-1];co[moved]=10*Lam*m+random.randrange(Lam*m)
    sums=sorted(co[v]+co[c] for v in co for c in ch[v]);assert len(set(co.values()))==m+1 and all(b>a for a,b in zip(sums,sums[1:])) and sums[-1]-sums[-2]>=4*Lam*m
    T1=32*Lam*m;pair=[(co[v],co[c]) for v in co for c in ch[v]]
    for tau in range(1024*Lam,T1+1,max(Lam,T1//40)): assert sum(q-p for p,q in pair if q<=tau)>=tau*tau/Lam*1e-7
    pl=set(co.values());sm=set(sums);P=[];E=[]
    def put(a,b,nbs):
        while 1:
            y=random.randrange(a+1,b)
            if y not in pl and all(y+x not in sm for x in nbs): pl.add(y);sm.update(y+x for x in nbs);P.append(y);return y
    band=(T1,T1+40*Q0*m+Lam)
    E.append((0,put(*band,[0])))
    for p,q in sorted(pair,key=lambda x:x[1]):
        u=random.random()
        if u<share:                                       # short: a edges, inner nodes in I_0
            a=random.choice((1,2,3,10,Q0));cur=p;w=q//(2*L)
            for i in range(a-1):
                y=put(q+w*i//(a-1),q+w*(i+1)//(a-1),[cur]+([q] if i==a-2 else []));E.append((cur,y));cur=y
            E.append((cur,q) if a>1 else (p,q))
        else:
            for cur in (p,q):
                for i in range(L*L+1):
                    hi=q+(2*i+1)*q//(2*L)
                    if hi>=T1: break
                    y=put(q+i*q//L,hi,[cur]);E.append((cur,y));cur=y
                y=put(*band,[cur]);E.append((cur,y))
    X=np.sort(np.array(list(co.values())+P));Z=np.sort(np.array([a+b for a,b in E]));assert len(set(X.tolist()))==len(X) and len(set(Z.tolist()))==len(Z)==len(E)
    cX,cZ=np.concatenate([[0],np.cumsum(X)]),np.concatenate([[0],np.cumsum(Z)])
    worst=up=cc=0
    for tau in [int(T1*(i/300)**2) for i in range(1,301)]:
        i=int(np.searchsorted(X,tau));k=int(np.searchsorted(Z,2*tau))
        w=tau-2*(tau*i-int(cX[i]))+(2*tau*k-int(cZ[k]))   # W-P0
        sp=sum(q-p for p,q in pair if q<=tau);worst=max(worst,(sp-tau-w)/(tau*tau/(L*Lam)));up=max(up,w/(tau*tau/Lam))
        if tau>=Lam: cc=max(cc,abs(k-i)/(20*L*L*(1+tau/Lam)))
    assert worst<=10 and up<=3 and cc<=1
    return kind,m,len(X),round(worst,2),round(up,3),round(cc,3)
print("width: tree, m, nodes, loss constant (10 allowed), upper constant (3 allowed), |Z-R_X-R_Y| against its bound")
for kind in ('star','binary','comb','mixed'):
    for m in (3,40,150): print("  ",run(kind,m,random.choice((.2,.6))))
