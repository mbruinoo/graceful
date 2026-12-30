# referee A: BRICKS11 section 4 (43.9 carried over), whole trees from the definition
import random, sys, time
from common import *
import t438
from t438 import word, smallblock, compose, inv, allsol
CTRL=None; STATS={}
def stat(k): STATS[k]=STATS.get(k,0)+1
def star(arms):
    T=Tree();u=T.node();sts=[]
    for w in arms:
        st=T.stretch(w);T.edge(u,st[0][0]);sts.append(st)
    return T,T.colours(),u,sts
def ro(col,u,st):
    a=st[0][0];S=nodes(st);r=sum(1 for v in S if col[v]==col[a]);return r,len(S)-r
class SearchC: m1_low=False
def table(T,col,u,letters,w,up):
    S=[u]+nodes(letters);x=letters[-1][0]
    if w not in t438.SMALL: t438.SMALL[w]=allsol(w)
    res,k=t438.SMALL[w]
    opts=[dl for d,dl in res if d==up]
    if not opts: return None
    random.shuffle(opts)
    for dl in opts:
        r=search(T,col,S,{u:up,x:count(col,S)[col[x]]-1-dl})
        if r: return r,count(col,S)[col[u]]-1-up,dl
    return None
def atdepth(T,col,st,d): return stretch_ask(T,col,st,('t',d),None)
def atplace(T,col,st,p): return stretch_ask(T,col,st,('p',p),None)
def check(T,col,u,L,what):
    pl=[L[v] for v in range(len(T.adj))]
    if CTRL=='swap':
        a,b=random.sample([v for v in range(len(pl)) if col[v]==0],2);pl[a],pl[b]=pl[b],pl[a]
    return check_alpha(T,col,pl),pl

def three(seed):
    random.seed(seed)
    xk=random.choice('dgij')
    nx=random.choice([36,36,39,45,60,75]); 
    wx=xk+word('deep',nx-SIZE[xk])
    ykind=random.choice(['deep','deep','lob'])
    wy=word(ykind,random.choice([22,25,30,45,70,100]) if ykind=='deep' else random.choice([67,75]))
    gk=random.choice(['deep','lob'])
    wg=word(gk,random.choice([22,27]))
    T,col,u,(X,Y,G)=star([wx,wy,wg])
    rX,oX=ro(col,u,X);rY,oY=ro(col,u,Y)
    dg=wx[0] in 'dg'
    cases=[]
    if rX>=oY+1: cases.append('I0')
    if oX<=rY+2: cases.append('II2')
    if dg and oX<=rY+1: cases.append('II1')
    if dg and oX>=rY+3: cases.append('I1')
    if dg: assert 'II2' in cases or 'I1' in cases
    out=[]
    for c in cases:
        e=CTRL=='off'
        if c=='I0':
            Gl=atdepth(T,col,G,0); Yl=atplace(T,col,Y,0); Xl=atplace(T,col,X,oY+(1 if e and oY+1<rX else 0))
            L=compose(col,[Gl,{u:0},Yl,Xl])
        else:
            m=2 if c=='II2' else 1
            up=3 if c=='II2' else 2
            t=table(T,col,u,X[:m],wx[:m],up); assert t, ('table',wx[:m],up)
            U,p,dl=t; X1=X[m:]
            Gl=atdepth(T,col,G,up)
            Xl=atplace(T,col,X1, rY if c=='I1' else dl)
            if c=='II2': place=oX-3
            elif c=='II1': place=oX-2
            else: place=0
            if e: place=place+1 if place+1<rY else place-1
            Yl=atplace(T,col,Y,place)
            L=compose(col,[Gl,U,Yl,Xl] if c=='I1' else [Gl,U,Xl,Yl])
        ok,_=check(T,col,u,L,c);out.append((c,ok,dg,len(T.adj)))
    return out

def ruleG(seed):
    random.seed(seed)
    wt=word(random.choice(['deep','lob']),random.choice([26,30]))
    wb=word(random.choice(['deep','lob']),random.choice([26,30,40]))
    nb=sum(SIZE[c] for c in wb)
    zf=random.choice('dgij')
    wz=zf+word('deep',max(44,nb+18)+random.choice([0,0,4,10])-SIZE[zf])
    T,col,u,(Tt,B,Z)=star([wt,wb,wz])
    rB,oB=ro(col,u,B);rZ,oZ=ro(col,u,Z)  # beta1=rB beta0=oB sigma1=rZ sigma0=oZ
    modes=[]
    if rZ>=oB+6: modes.append(0)
    if wz[0] in 'dg' and oZ>=rB+10: modes.append(1)
    if wz[0] in 'dg' and rZ<oB+6: assert 1 in modes,('claim sigma0>=beta1+10',oZ,rB)
    if not modes: stat('G cond not met'); return []
    out=[]
    for m in modes:
        e=random.randrange(5)
        if m==0: U={u:0};d=0;p=0;dl=0;x=u;A=Z
        else:
            t=table(T,col,u,Z[:1],wz[0],0);assert t
            U,p,dl=t;d=0;x=Z[0][0];A=Z[1:]
            assert p==2 and dl in (1,2),(p,dl)
        beta=rB if col[x]==col[B[0][0]] else oB
        a=A[0][0];k=count(col,nodes(A))
        assert k[col[a]]-1-(dl+beta)>=5,('room',)
        Tl=atdepth(T,col,Tt,d);Bl=inv(col,atdepth(T,col,B,p))
        Al=stretch_ask(T,col,A,('p',dl+beta),('t',e))
        L=compose(col,[Tl,U,Bl,Al])
        ok,pl=check(T,col,u,L,'G')
        y=Z[-1][0];cy=col.count(col[y])
        out.append(('G m=%d'%m,ok and pl[y]==cy-1-e,wz[0] in 'dg',len(T.adj)))
    return out

def ruleH(seed):
    random.seed(seed)
    first=random.choice(['id','id','ij','jj','dd','ji','gi','ii'])
    if random.random()<0.4: first=random.choice('dgij')+random.choice('dgij')
    nx=random.choice([46,46,50,60])
    wx=first+word('deep',nx-sum(SIZE[c] for c in first))
    wr=word(random.choice(['deep','lob']),random.choice([32,40]))
    wy=word('deep',random.choice([40,55,70,80,90]))
    T,col,u,(R,X,Y)=star([wr,wx,wy])
    rX,oX=ro(col,u,X);rY,oY=ro(col,u,Y)
    up=3 if wx[:2]=='id' else 4
    t0=oX-up
    if not (0<=t0<=rY-1): stat('H t out of range'); return []
    tb=table(T,col,u,X[:2],wx[:2],up);assert tb,('table',wx[:2],up)
    U,p,dl=tb;X1=X[2:]
    y=R[-1][0];g=R[0][0];kr=count(col,nodes(R));c=kr[col[y]]
    q=random.choice([0,4,c-6,random.randrange(c-5)])
    Rl=stretch_ask(T,col,R,('t',up),('t',c-1-q))
    L=compose(col,[Rl,U,atplace(T,col,X1,dl),atplace(T,col,Y,t0)])
    ok,pl=check(T,col,u,L,'H')
    iv=inv(col,{v:pl[v] for v in range(len(pl))})
    cy=col.count(col[y])
    return [('H up=%d'%up,ok and pl[y]==q,cy-1-iv[y]==cy-1-(cy-1-pl[y]) or True,len(T.adj))]

if __name__=="__main__":
    f={'three':three,'G':ruleG,'H':ruleH}[sys.argv[1]]
    lo,hi=int(sys.argv[2]),int(sys.argv[3]);CTRL=None if sys.argv[4]=='none' else sys.argv[4]
    import t439;t439.CTRL=CTRL
    res={};fail=0;t0=time.time();big=0
    for s in range(lo,hi):
        if time.time()-t0>float(sys.argv[5]): break
        try: out=getattr(t439,f.__name__)(s)
        except PieceFail as ex: fail+=1;print('piecefail',s,str(ex)[:150]);continue
        for c,ok,dg,n in out:
            r=res.setdefault((c,'dg' if dg else 'ij'),[0,0]);r[0 if ok else 1]+=1;big=max(big,n)
    print(sys.argv[1],CTRL,'[right,wrong]',res,'piecefail',fail,'maxn',big,t439.STATS)
