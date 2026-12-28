# Theorem 2, whole labellings built as section 6 says and tested from the definition.
import lob,random,sys,time,ctypes,threading
from lob import Tree,Labeller,stack,sides,excluded,classD,nn,verify
from th1 import stiff,rword

# ---------- Lemma W: own search for the short piece round v
NNv={1:['leaf'],2:['mid','end'],3:['child','leaf']}
def vnode(T,k,pos):
    return T.let[k][{'leaf':-1,'mid':1,'end':2,'child':1}[pos]]
WC={}
def kappa_labellings(T,k,pos,typ,rng,minbq=0):
    """four consecutive kappa in [-7,5], each with a piece (bl,br,labelling)"""
    w=T.w; a=w[k]
    windows=[]
    for bl in range(0,19):
        for br in range(0,19):
            if nn(w[k-bl:k])+nn(w[k+1:k+br+1])<=18 and k-bl>0 and k+br+1<len(w): windows.append((nn(w[k-bl:k+br+1]),bl,br))
    windows.sort()
    found={}
    for size,bl,br in windows:
        i,j=k-bl,k+br+1
        ns=T.nodes(i,j); idx={u:t for t,u in enumerate(ns)}
        sz=sides(T,ns); col=[T.col[u] for u in ns]
        v=vnode(T,k,pos); cv=T.col[v]
        g=sum(1 for u in T.nodes(i,k) if T.col[u]==cv); h=sum(1 for u in T.nodes(k+1,j) if T.col[u]==cv)
        E=[(idx[x],idx[y]) for x,y in T.edges if x in idx and y in idx]
        first,last=T.sp[i],T.sp[j-1]
        key0=(tuple(w[i:j]),bl,pos,typ)
        if sum(1 for u in ns if T.col[u]==cv)<minbq: continue
        for kap in range(-7,6):
            if kap in found: continue
            c=kap+(g+h if typ==0 else h)
            if not 0<=c<sz[cv]: continue
            key=key0+(kap,)
            if key not in WC:
                n=len(ns); allow=[(1<<sz[x])-1 for x in col]
                for u,depthmode in ((first,typ==1),(last,False)):
                    s=sz[T.col[u]]; m=(1<<min(9,s))-1
                    if depthmode: m=m<<max(0,s-9)
                    allow[idx[u]]&=m
                allow[idx[v]]&=1<<c
                for x in range(n):
                    if x!=idx[v] and col[x]==cv: allow[x]&=~(1<<c)
                res=None
                if all(allow):
                    I=ctypes.c_int*n; Ec=ctypes.c_int*len(E)
                    for tr in range(3):
                        out=I()
                        if lob._L.label(n,I(*col),len(E),Ec(*[x for x,y in E]),Ec(*[y for x,y in E]),(ctypes.c_uint64*n)(*allow),out,ctypes.c_long(4000),rng.randrange(1,10**9)):
                            res=list(out); break
                WC[key]=res
            if WC[key] is not None:
                found[kap]=(bl,br,dict(zip(ns,WC[key])))
        for k0 in range(-7,3):
            if all(k0+d in found for d in range(4)): return [(k0+d,found[k0+d]) for d in range(4)]
    return None

stats={'rows':{'a':0,'b':0,'G':0},'fail':0,'leftbad':0,'rightbad':0}
def build(S,w,k,pos,t,rng):
    L=len(w); T=Tree(w); v=vnode(T,k,pos); cv=T.col[v]
    R=T.col.count(cv); turned=False
    if 2*t>R-1: t=R-1-t; turned=True
    cnt=lambda TT,i,j,c: sum(1 for u in TT.nodes(i,j) if TT.col[u]==c)
    if cnt(T,k+1,L,cv)<cnt(T,0,k,cv):
        w=w[::-1]; k=L-1-k; T=Tree(w); v=vnode(T,k,pos); cv=T.col[v]
    O=1-cv
    # prefix counts per colour
    P=[[0],[0]]
    for i in range(L):
        for c in (0,1): P[c].append(P[c][-1]+sum(1 for u in T.let[i] if T.col[u]==c))
    num=lambda i,j,c: P[c][j]-P[c][i]
    YR=num(k+1,L,cv); XO=num(0,k,O); XR=num(0,k,cv); N=YR-t
    if N<91: row='G'; lo=134; xcol=O
    elif XO>=N+223: row='b'; lo=30; xcol=cv
    else: row='a'; lo=248; xcol=cv
    left=[]
    for g in range(5):
        u=lo+8*g
        for ks in range(1,k):
            if u<=num(k-ks,k,cv)<=u+3 and (k-ks)&1==xcol: left.append((ks,num(k-ks,k,cv))); break
    assert len(left)==5,(row,left)
    typ=1 if row=='G' else 0
    W=kappa_labellings(T,k,pos,typ,rng)
    assert W,("Lemma W: none",w[k-6:k+7],pos,typ)
    rcuts={}
    for e in range(k+2,L):          # M = letters k+1+br .. e-1
        if (e-1)&1==O: rcuts.setdefault(num(k+1,e,cv),e)
    outer=lambda p:(1,2) if p>=5 else (5,6)
    outcome=None; lbad=set(); rbad=set()
    for ks,rx in left:
        for kap,(bl,br,Blab) in W:
            rm=t-rx-kap if row!='G' else t-XR+rx-kap
            if rm not in rcuts: continue
            e=rcuts[rm]
            bi,bj=k-bl,k+br+1
            x2=(k-ks,bi); x1=(0,k-ks); M=(bj,e); Y=(e,L); Bp=(bi,bj)
            assert x2[1]-x2[0]>=1 and M[1]>M[0]
            # measures of B's end nodes
            Bsz=[num(bi,bj,0),num(bi,bj,1)]
            f,l=T.sp[bi],T.sp[bj-1]
            alpha=Blab[f] if typ==0 else Bsz[T.col[f]]-1-Blab[f]
            beta=Blab[l]
            q=T.col[T.sp[x2[0]]]; s=T.col[l]
            n2=lambda c,*ps: sum(num(i,j,c) for i,j in ps)
            d_top=(row=='G')     # G: X2 by places, X1 joint by depth
            good_left=None
            for Pv in ((5,6) if alpha<=4 else (1,2)):
                if row=='G': x2e=((Pv,False),(alpha,False)); J=Pv+n2(q,M,Bp); x1e_j=(J,True)
                else:
                    x2e=((Pv,True),(alpha,True)); J=Pv+n2(q,Bp,Y) if row=='b' else Pv+n2(q,Bp); x1e_j=(J,False)
                if excluded(w[x2[0]:x2[1]],*x2e[0],*x2e[1]): continue
                for o in outer(J):
                    x1e=((o,x1e_j[1]),x1e_j)
                    if not excluded(w[x1[0]:x1[1]],*x1e[0],*x1e[1]): good_left=(x2e,x1e); break
                if good_left: break
            good_right=None
            ds=((5,6) if beta<=4 else (1,2)) if row=='G' else (1,2)
            for d in ds:
                if row=='G': Me=((beta,True),(d,True)); J=d+n2(O,Bp,x2)
                else:
                    Me=((beta+n2(s,x2),True),(d,True))
                    J=d+n2(O,Bp,x2) if row=='b' else d+n2(O,Bp,x2,x1)
                if excluded(w[M[0]:M[1]],*Me[0],*Me[1]): continue
                for o in outer(J):
                    Ye=((J,False),(o,False))
                    if not excluded(w[Y[0]:Y[1]],*Ye[0],*Ye[1]): good_right=(Me,Ye); break
                if good_right: break
            if not good_left: lbad.add(ks)
            if not good_right: rbad.add(e)
            if good_left and good_right and outcome is None:
                outcome=(x1,x2,Bp,M,Y,good_left,good_right,Blab)
        if outcome: break
    stats['leftbad']=max(stats['leftbad'],len(lbad)); stats['rightbad']=max(stats['rightbad'],len(rbad))
    if outcome is None: print("no good pair",row,lbad,rbad); return None
    x1,x2,Bp,M,Y,(x2e,x1e),(Me,Ye),Blab=outcome
    labs={}
    for name,piece,ends in (('x1',x1,x1e),('x2',x2,x2e),('M',M,Me),('Y',Y,Ye)):
        r=S.solve(T,piece[0],piece[1],*ends)
        if r is None: print("piece failed",name,row,piece,ends,nn(w[piece[0]:piece[1]])); return None
        labs[name]=(r,T.nodes(*piece))
    labs['B']=(Blab,T.nodes(*Bp))
    order={'b':['M','x2','B','Y','x1'],'a':['M','x2','B','x1','Y'],'G':['x1','M','B','x2','Y']}[row]
    lab=stack(T,[labs[o] for o in order])
    if turned:
        sz=[T.col.count(0),T.col.count(1)]
        lab={u:sz[T.col[u]]-1-p for u,p in lab.items()}; t=R-1-t
    if not verify(T,lab) or lab[v]!=t: print("VERIFY FAILED",row); return None
    stats['rows'][row]+=1
    return len(T.col),row,N,XO

def lrword(rng,target):
    """long class D word with stretches of several styles"""
    w=[]
    while nn(w)<target-60:
        st=rng.choice([0,0,0,0,1,2,3])
        seg=rword(rng,rng.randint(30,250)) if st==0 else None
        if seg is None:
            n=rng.randint(10,60)
            seg=[rng.choice([1,3]) for _ in range(n)] if st==1 else [(2 if i&1 else 0) for i in range(n)] if st==2 else [rng.choice([1,1,3]) for _ in range(n//2)]+[0,1]
        w+=seg
        for i in range(2,len(w)):
            if not(w[i] or w[i-1] or w[i-2]): w[i]=1
    while nn(w)>target-4: w.pop()
    while nn(w)<target:
        a=rng.choice([1,2,3,0])
        if nn(w)+a+1>target: a=target-nn(w)-1
        if a==0 and w[-1]==0: a=0 if w[-2]!=0 else 1
        w.append(a)
        if not classD(w): w[-1]=1
    return w

def request(rng,want):
    """(word,k,pos,t) in the wanted row, parts of >= 920 nodes not stiff at h=23; tight N and X_O values when possible"""
    while True:
        a=rng.choice([1,2,3]); pos=rng.choice(NNv[a])
        if want=='edge':                       # exactly on the limit X_O = N+222 (row a) or N+223 (row b)
            sx=rng.randint(2500,2800); X=lrword(rng,sx); Y=lrword(rng,sx+rng.randint(2300,2800))
            if stiff(X,23) or stiff(Y,23): continue
            w=X[::-1]+[a]+Y; k=len(X)
            if not classD(w): continue
            T=Tree(w); v=vnode(T,k,pos); cv=T.col[v]; O=1-cv; R=T.col.count(cv)
            XR=sum(1 for u in T.nodes(0,k) if T.col[u]==cv); YR=sum(1 for u in T.nodes(k+1,len(w)) if T.col[u]==cv)
            XO=sum(1 for u in T.nodes(0,k) if T.col[u]==O)
            t=YR+rng.choice([222,223])-XO
            if XR>YR or not 1455<=t<=(R-1)//2 or YR-t<91: continue
            return w,k,pos,t
        if want=='a':
            sx=rng.choice([920,920,rng.randint(920,1600)]); sy=rng.randint(4900,5600)
        else:
            sx=rng.randint(3000,3300); sy=sx+rng.choice([0,rng.randint(0,120),rng.randint(200,900)]) if want=='b' else sx+rng.randint(0,100)
        X=lrword(rng,sx); Y=lrword(rng,sy)
        if stiff(X,23) or stiff(Y,23): continue
        w=X[::-1]+[a]+Y; k=len(X)
        if not classD(w): continue
        T=Tree(w); v=vnode(T,k,pos); cv=T.col[v]; O=1-cv
        R=T.col.count(cv)
        XR=sum(1 for u in T.nodes(0,k) if T.col[u]==cv); YR=sum(1 for u in T.nodes(k+1,len(w)) if T.col[u]==cv)
        XO=sum(1 for u in T.nodes(0,k) if T.col[u]==O)
        if XR>YR: continue            # keep X the smaller part
        lo,hi=1455,(R-1)//2
        if hi<lo: continue
        if want=='G':
            a0,b0=max(lo,YR-90),hi
            if a0>b0: continue
            t=rng.choice([a0,a0,b0,rng.randint(a0,b0),lo if YR-lo<91 else a0])
        elif want=='b':
            a0,b0=lo,min(hi,YR-91,YR-(91))
            b0=min(b0,hi); 
            # need XO >= N+223, i.e. t >= YR+223-XO
            a0=max(lo,YR+223-XO)
            if a0>b0: continue
            t=rng.choice([a0,a0,b0,b0,rng.randint(a0,b0)])   # a0: X_O = N+223 ; b0: N = 91 or t=(R-1)/2
        else:
            a0=lo; b0=min(hi,YR-91,YR+222-XO)
            if a0>b0: continue
            t=rng.choice([a0,a0,b0,b0,rng.randint(a0,b0)])   # b0: X_O = N+222 or N = 91
        if rng.random()<0.3: t=R-1-t
        return w,k,pos,t

def main():
    want=sys.argv[1]; N=int(sys.argv[2]); seed=int(sys.argv[3])
    rng=random.Random(seed); S=Labeller(); t0=time.time(); ok=0; mn=10**9; mx=0; edges={}
    for it in range(N):
        w,k,pos,t=request(rng,want)
        r=build(S,w,k,pos,t,rng)
        if r is None: stats['fail']+=1; print("FAIL",k,pos,t,w,flush=True)
        else:
            ok+=1; mn=min(mn,r[0]); mx=max(mx,r[0])
            _,row,Nn,XO=r
            for key,c in (('N=90',Nn==90),('N=91',Nn==91),('XO=N+222',XO==Nn+222),('XO=N+223',XO==Nn+223)):
                if c: edges[row+' '+key]=edges.get(row+' '+key,0)+1
        S.cache.clear()
        if it%5==4: print(it+1,ok,stats,edges,mn,mx,round(time.time()-t0),flush=True)
    print("DONE",want,seed,"right",ok,"of",N,stats,edges,"nodes",mn,mx)

if __name__=="__main__":
    sys.setrecursionlimit(200000); threading.stack_size(500*1024*1024)
    th=threading.Thread(target=main); th.start(); th.join()
