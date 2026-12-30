# referee A: BRICKS11 section 3 (43.8 carried over), whole trees tested from the definition
import random, sys, time, os
from common import *
from small import allsol

def kindof(w): return 'deep' if w[0] in 'dgij' else 'lob'
def word(kind,n):
    while True:
        w=[];t=0
        while t<n:
            c=random.choice('dgij' if kind=='deep' else '0123'); 
            if kind=='lob' and c=='0' and w[-2:]==['0','0']: continue
            w.append(c);t+=SIZE[c]
        return ''.join(w)
def colcount(T,root,exclude):
    c=[0,0];st=[(root,exclude,0)];all_=[]
    while st:
        a,p,k=st.pop();c[k]+=1;all_.append(a)
        for b in T.adj[a]:
            if b!=p: st.append((b,a,1-k))
    return c,all_

# ---- shape: leaf = ('L',word); junction = ('J',Rword,case,[kid,kid],i)  i = index of outweighed kid (a) or chosen kid (b)
def size(x):
    if x[0]=='L': return sum(SIZE[c] for c in x[1])
    return sum(SIZE[c] for c in x[1])+1+size(x[3][0])+size(x[3][1])
def pick(mixed): return random.choice(['deep','lob']) if mixed else 'deep'
def gen(h,extra,mixed):
    base=75 if mixed else 29
    k=pick(mixed)
    n=max(base,extra+random.choice([0,0,0,3,9]))
    if h==0: return ('L',word(k,n))
    case=random.choice('ab')
    if case=='a':
        kids=[gen(random.randrange(h),0,mixed) for _ in range(2)]
        i=random.randrange(2)
        n=max(base,size(kids[i])+22+extra+random.choice([0,0,0,5]))
        return ('J',word(k,n),'a',kids,i)
    i=random.randrange(2)
    other=gen(random.randrange(h),0,mixed)
    ch=gen(h-1,size(other)+22,mixed)
    kids=[other,None];kids[i]=ch;kids[1-i]=other
    return ('J',word(k,n),'b',kids,i)

def build(T,x,parent):
    "build nodes; returns dict describing"
    if x[0]=='L':
        st=T.stretch(x[1]); T.edge(parent,st[0][0]) if parent is not None else None
        return {'t':'L','w':x[1],'st':st}
    st=T.stretch(x[1]); u=T.node(); T.edge(st[-1][0],u)
    if parent is not None: T.edge(parent,st[0][0])
    kids=[build(T,k,u) for k in x[3]]
    return {'t':'J','w':x[1],'st':st,'u':u,'case':x[2],'i':x[4],'kids':kids}
def first(k): return k['st'][0][0]
def allnodes(N):
    if N['t']=='L': return nodes(N['st'])
    return nodes(N['st'])+[N['u']]+allnodes(N['kids'][0])+allnodes(N['kids'][1])

class Cond(Exception): pass
STATS={}
def stat(k): STATS[k]=STATS.get(k,0)+1
CTRL=None
SMALL={}
def smallblock(T,col,u,letters,w,want_p):
    "U = u + letters; returns (labelling,d,p,delta) from exhaustive table"
    S=[u]+nodes(letters); x=letters[-1][0]
    key=(w,)
    if key not in SMALL: SMALL[key]=allsol(w)
    res,k=SMALL[key]
    for d,dl in res:
        if not want_p(w,d,dl): continue
        r=search(T,col,S,{u:d,x:count(col,S)[col[x]]-1-dl})
        if r is None: continue
        p=count(col,S)[col[u]]-1-d
        if p<=4: return r,d,p,dl
    raise PieceFail(('table',w))

def compose(col,blocks):
    out={};base=[0,0]
    for B in blocks:
        for v,x in B.items(): assert v not in out; out[v]=x+base[col[v]]
        for v in B: base[col[v]]+=1
    return out
def inv(col,L):
    k=count(col,list(L)); return {v:k[col[v]]-1-x for v,x in L.items()}

class Ctx:
    def __init__(s,T,col,m1_low=False): s.T=T;s.col=col;s.m1_low=m1_low
def split(C,N):
    "for junction N in case b: is chosen child stretch cut?"
    ch=N['kids'][N['i']]
    if ch['t']=='J' and ch['case']=='a':
        other=N['kids'][1-N['i']]; need=len(allnodes(other))+22
        acc=0
        for L,(x,o) in enumerate(ch['st']):
            acc+=len(o)
            if acc>=need: return L+1
        raise Cond('nocut')
    return None

def mid(C,N,u,Sst,Sw,chosen_both,B):
    """choose m for chosen piece S (read from u) against outweighed branch B; returns U-block data, A-stretch, beta, etc"""
    T,col=C.T,C.col
    Bn=allnodes(B); b=first(B); uc=col[u]; x_is=None
    beta=[0,0]
    for v in Bn: beta[0 if col[v]==uc else 1]+=1
    beta0,beta1=beta
    S=nodes(Sst); s0=sum(1 for v in S if col[v]==uc); s1=len(S)-s0
    if kindof(Sw)=='deep':
        assert len(S)>=len(Bn)+13
        if s1>=beta0+6 and not (CTRL=='low' and Sw[0] in 'dg' and s0>=beta1+10): m=0
        else:
            if Sw[0] not in 'dg': raise Cond('cond (a) fails')
            m=1
        stat('deep m=%d first %s'%(m,Sw[0]))
        if m==0: U={u:0};d=p=dl=0; xn=u
        else:
            U,d,p,dl=smallblock(T,col,u,Sst[:1],Sw[0],lambda w,d,dl: d==(0 if C.m1_low else 2))
            xn=Sst[0][0]
    else:
        assert len(S)>=len(Bn)+18
        m=1 if s0>=beta1+7 else 2
        stat('lob m=%d'%m)
        U,d,p,dl=smallblock(T,col,u,Sst[:m],Sw[:m],lambda w,d,dl: d<=4 and (dl==0 if len(w)==1 else dl<=2))
        xn=Sst[m-1][0]
    A=Sst[m:]
    nb=sum(1 for v in Bn if col[v]==col[xn])
    place=dl+nb
    if CTRL=='nobeta': place=dl
    k=count(col,nodes(A)); a=A[0][0]
    if CTRL!='nobeta': assert k[col[a]]-1-place>=5,('room',k[col[a]],place)
    return U,d,p,dl,A,place

def childbranch(C,N,e):
    "label branch whose first stretch is not chosen (or junction via P), first node at depth e"
    T,col=C.T,C.col
    if N['t']=='L':
        return stretch_ask(T,col,N['st'],('t',e),None)
    return P(C,N,N['st'],e,lowerend=True)

def P(C,N,Rst,e,lowerend=False,chosen_both=False):
    """tree of R (Rst, root-down order) + junction N and below, upper end of R at depth e."""
    T,col=C.T,C.col;u=N['u'];Rw=N['w'][len(N['w'])-len(Rst):]
    if N['case']=='a':
        B=N['kids'][N['i']]; Tp=N['kids'][1-N['i']]
        S=Rst[::-1]; Sw=Rw[::-1]
        U,d,p,dl,A,place=mid(C,N,u,S,Sw,chosen_both,B)
        Tl=childbranch(C,Tp,d)
        Bl=inv(col,childbranch(C,B,p))
        Al=stretch_ask(T,col,A,('p',place),('t',e))
        return compose(col,[Tl,U,Bl,Al])
    d,low=Q(C,N)
    Rl=stretch_ask(T,col,Rst[::-1],('t',d),('p',e))
    return inv(col,compose(col,[Rl,low]))

def Q(C,N):
    T,col=C.T,C.col;u=N['u']
    ch=N['kids'][N['i']]; B=N['kids'][1-N['i']]
    cut=split(C,N)
    both=cut is not None
    if both:
        Sst=ch['st'][:cut]; Sw=ch['w'][:cut]; stat('cut '+kindof(Sw))
    else: Sst=ch['st']; Sw=ch['w']
    U,d,p,dl,A,place=mid(C,N,u,Sst,Sw,both,B)
    Bl=inv(col,childbranch(C,B,p))
    Y=[];dA=1
    if both:
        Y=[inv(col,P(C,ch,ch['st'][cut:],1,chosen_both=True))];dA=1
    elif ch['t']=='J':
        assert ch['case']=='b'
        dA,low=Q(C,ch); Y=[low]
    Al=stretch_ask(T,col,A,('p',place),('t',dA))
    return d,compose(col,[U,Bl,Al]+Y)

def run(seed,mixed,maxn=520,h=None):
    random.seed(seed)
    while True:
        hh=h or random.choice([1,1,2,2,3])
        R=gen(hh,0,mixed)
        if R[0]!='J' or size(R)>maxn: continue
        T=Tree();N=build(T,R,None);col=T.colours()
        C=Ctx(T,col,m1_low=(CTRL=='low'))
        e=random.randrange(5)
        try:
            L=P(C,N,N['st'],e)
        except Cond as ex:
            stat('skipped cond'); continue
        pl=[L[v] for v in range(len(T.adj))]
        return T,col,pl,N,e

if __name__=="__main__":
    mixed=sys.argv[1]=='mixed'; lo,hi=int(sys.argv[2]),int(sys.argv[3]); CTRL_=sys.argv[4] if len(sys.argv)>4 else None
    CTRL=CTRL_
    import t438; t438.CTRL=CTRL_
    ok=bad=fail=0;big=0;t0=time.time()
    for s in range(lo,hi):
        if time.time()-t0>float(sys.argv[5] if len(sys.argv)>5 else 160): break
        try:
            T,col,pl,N,e=t438.run(s,mixed,maxn=int(os.environ.get("MAXN",900 if mixed else 450)))
        except PieceFail as ex:
            fail+=1; print('piecefail',s,str(ex)[:200],flush=True); continue
        if CTRL_=='swap':
            a,b=random.sample([v for v in range(len(pl)) if col[v]==0],2); pl[a],pl[b]=pl[b],pl[a]
        top=N['st'][0][0]; k=col.count(col[top])
        g=check_alpha(T,col,pl) and pl[top]==k-1-e
        ok+=g;bad+=not g;big=max(big,len(T.adj))
    print(sys.argv[1:4],CTRL_,'ok',ok,'bad',bad,'piecefail',fail,'maxn',big,t438.STATS)
