import sys
sys.path.insert(0,'/home/user/graceful/src/attack2/explore/cpsum')
import cpsum
R_=lambda a,b: set(range(a,b+1))

def legs_from(m,t,B,R,abc,beta):
    a,b,c=abc
    L=set()
    for p,x in beta.items():
        L.add((B+p-x, B+p))                      # difference leg (inner,outer)
        mu=R+1-p
        L.add((x+B+mu, x))                       # sum leg
    for u,w in ((a,b),(b,c),(c,a)):
        L.add((B+u+B+w, B+u))                    # outer B+u, d=B+w, inner=outer+d
    return L

def dcheck(L,m,k):
    """definition checker; L set of (inner,outer)"""
    if len(L)!=k: return 'count'
    tgt=R_(m+1,m+2*k)
    labs=[x for p in L for x in p]
    if sorted(labs)!=sorted(tgt): return 'labels'
    ds=[abs(i-o) for i,o in L]
    if sorted([i for i,o in L]+ds)!=sorted(tgt): return 'inner+d'
    if any(abs(i-o)>=i for i,o in L): return 'd<inner'
    return None

def frame_ids(m,t,B,R,abc,beta):
    """generic frame data + tiling; returns dict of problems"""
    a,b,c=abc
    prob=[]
    P=set(beta); X=set(beta.values())
    if len(X)!=len(beta): prob.append('beta not inj')
    if X!=R_(m+1,B): prob.append('X!=[m+1,B]')
    if len(P)!=t: prob.append('|P|!=t')
    mu=lambda r:R+1-r
    if {mu(p) for p in P}!=P: prob.append('P not sym')
    if a+b+c!=2*t+7-m: prob.append('abc sum')
    Gam=[a,b,c,a+b+B,b+c+B,c+a+B]
    if set(Gam)!={mu(g) for g in Gam}: prob.append('Gamma not sym')
    if b+c+B!=R: prob.append('b+c+B!=R')
    D=[p-x for p,x in beta.items()]
    mD=[mu(d) for d in D]
    tot=Gam+sorted(P)+D+mD
    if sorted(tot)!=list(range(1,R+1)): prob.append('tiling')
    return prob

def G_beta(m,v):
    t=2*m+v; n=2*m-v-4
    sig=cpsum.solve(m-1,v+3)
    assert len(sig)==n
    be={}
    for i in range(v+2):
        be[m+3+2*i]=m+1+i
        be[5*m+3*v+4-2*i]=3*m+v-i
    for i in range(1,n+1):
        be[2*m+2*v+5+i]=3*m-1-sig[i]
    return be

def G_legs(m,v):
    t=2*m+v;B=3*m+v;R=6*m+3*v+6
    be=G_beta(m,v)
    return legs_from(m,t,B,R,(1,m+1,2*m+2*v+5),be),be,(t,B,R)

def T_beta(m):
    be={}
    for i in range(m): be[m+3+2*i]=m+1+i
    for i in range(1,m-1): be[4*m+1+i]=3*m-1-i
    for j in range(m//2):
        be[8*m-2-4*j]=4*m-3-2*j
        be[8*m-4-4*j]=4*m-2-2*j
    return be

def T_legs(m):
    t=3*m-2;B=4*m-2;R=9*m
    be=T_beta(m)
    return legs_from(m,t,B,R,(1,m+2,4*m),be),be,(t,B,R)

def sub(be,ps): return {p:be[p] for p in ps}
def Dset(be): return {p-x for p,x in be.items()}
def Xset(be): return set(be.values())
def Pset(be): return set(be)

def G_ident(m,v):
    out={}
    L,be,(t,B,R)=G_legs(m,v)
    out['frame']=not frame_ids(m,t,B,R,(1,m+1,2*m+2*v+5),be)
    mu=lambda r:R+1-r
    G=set(range(m+3,m+2*v+6,2))
    bot=sub(be,[m+3+2*i for i in range(v+2)])
    top=sub(be,[5*m+3*v+4-2*i for i in range(v+2)])
    core={p:x for p,x in be.items() if p not in bot and p not in top}
    out['bot D']=Dset(bot)==R_(2,v+3)
    out['bot X']=Xset(bot)==R_(m+1,m+v+2)
    out['bot P=G']=Pset(bot)==G
    out['top D']=Dset(top)==R_(2*m+v+3,2*m+2*v+4)
    out['top X']=Xset(top)==R_(3*m-1,3*m+v)
    out['top P=muG']=Pset(top)=={mu(g) for g in G}
    out['core P']=Pset(core)==R_(2*m+2*v+6,4*m+v+1)
    out['core P sym']={mu(p) for p in core}==set(core)
    out['core X']=Xset(core)==R_(m+v+3,3*m-2)
    comb=set(range(m+1,m+2*v+6,2))
    out['comb=m+1+G']=comb=={m+1}|G and len(comb)==v+3
    out['core D']=Dset(core)==R_(v+4,2*m+v+2)-comb
    out['comb in core-D interval']=comb<=R_(v+4,2*m+v+2)
    Gam={1,m+1,2*m+2*v+5,4*m+v+2,5*m+3*v+6,R}
    out['Gamma']=Gam=={1,m+1,2*m+2*v+5,4*m+v+2,5*m+3*v+6,R}
    out['Gamma computed']={1,m+1,2*m+2*v+5,m+1+B+1,m+1+2*m+2*v+5+B,2*m+2*v+5+1+B}==Gam
    low=R_(1,2*m+2*v+5)
    lowparts=[{1},R_(2,v+3),R_(v+4,2*m+v+2),R_(2*m+v+3,2*m+2*v+4),{2*m+2*v+5}]
    # [v+4,2m+v+2] contains comb (Gamma m+1 and G)
    out['L tiled']=sorted(x for s in lowparts for x in s)==sorted(low)
    out['X union']=R_(m+1,m+v+2)|R_(m+v+3,3*m-2)|R_(3*m-1,3*m+v)==R_(m+1,B)
    out['mid+mu(L)']=R_(4*m+v+2,R)=={mu(x) for x in low}
    out['n']=len(core)==2*m-v-4
    return out

def T_ident(m):
    out={}
    L,be,(t,B,R)=T_legs(m)
    out['frame']=not frame_ids(m,t,B,R,(1,m+2,4*m),be)
    mu=lambda r:R+1-r
    teeth=set(range(m+3,3*m+2,2))
    bot=sub(be,[m+3+2*i for i in range(m)])
    core=sub(be,[4*m+1+i for i in range(1,m-1)])
    top={p:x for p,x in be.items() if p not in bot and p not in core}
    out['bot D']=Dset(bot)==R_(2,m+1)
    out['bot X']=Xset(bot)==R_(m+1,2*m)
    out['bot P teeth']=Pset(bot)==teeth
    out['core D']=Dset(core)==set(range(m+4,3*m-1,2))
    out['core X']=Xset(core)==R_(2*m+1,3*m-2)
    out['core P']=Pset(core)==R_(4*m+2,5*m-1)
    out['core P sym']={mu(p) for p in core}==set(core)
    tD={p-x for p,x in top.items()}
    out['top D']=tD==set(range(3*m+3,4*m+2,2))|set(range(3*m,4*m-1,2))
    out['top D odd part']={4*m+1-2*j for j in range(m//2)}==set(range(3*m+3,4*m+2,2))
    out['top D even part']={4*m-2-2*j for j in range(m//2)}==set(range(3*m,4*m-1,2))
    out['top X']=Xset(top)==R_(3*m-1,4*m-2)
    out['top P']=Pset(top)=={mu(p) for p in teeth}=={x for x in range(6*m,8*m-1,2)}
    Gam={1,m+2,4*m,5*m+1,8*m-1,9*m}
    gm=[1,m+2,4*m,m+2+1+B,m+2+4*m+B,4*m+1+B]
    out['Gamma']=set(gm)==Gam
    out['L tiled']=sorted([1,m+2,4*m]+list(R_(2,m+1))+sorted(teeth)+sorted(Dset(core))+sorted(tD))==list(range(1,4*m+2))
    out['mid']=R_(5*m,9*m)=={mu(x) for x in range(1,4*m+2)}
    return out

if __name__=='__main__':
    bad=0;cnt=0
    gl={}
    for m in range(3,201):
        for v in range(0,m-2):
            L,be,(t,B,R)=G_legs(m,v)
            k=4*m+3+2*v
            e=dcheck(L,m,k)
            idn=G_ident(m,v)
            f=[x for x,y in idn.items() if not y]
            cnt+=1
            if e or f:
                bad+=1;print('G FAIL',m,v,e,f)
            gl[(m,v)]=L
    print('G blocks',cnt,'fail',bad)
    bad=0;cnt=0;tl={}
    for m in range(2,301,2):
        L,be,(t,B,R)=T_legs(m)
        e=dcheck(L,m,6*m-1)
        f=[x for x,y in T_ident(m).items() if not y]
        cnt+=1
        if e or f: bad+=1;print('T FAIL',m,e,f)
        tl[m]=L
    print('T blocks',cnt,'fail',bad)
    # compare to repo
    sys.path.insert(0,'/home/user/graceful/src/attack2/explore/windowodd')
    import famg,famt
    diff=0
    for (m,v),L in gl.items():
        if m>200: continue
        r=famg.G_legs(m,v)
        r=set(r) if not isinstance(r,tuple) else set(r[0])
        r={tuple(x) for x in r}
        if r!=L and {(b,a) for a,b in r}!=L: diff+=1
    print('G repo diff',diff)
    diff=0
    for m,L in tl.items():
        r=famt.T1_legs(m)
        r=set(r) if not isinstance(r,tuple) else set(r[0])
        r={tuple(x) for x in r}
        if r!=L and {(b,a) for a,b in r}!=L: diff+=1
    print('T repo diff',diff)
