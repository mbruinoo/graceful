# Theorem 1, whole labellings built as section 4 says and tested from the definition.
import lob,random,sys,time
from lob import Tree,Labeller,stack,sides,excluded,classD,nn,verify
sys.setrecursionlimit(100000)

def stiff(side,h):   # side = letters read outward from v-hat
    r=side[h:]
    if len(r)<3: return False
    body=r[:-1]
    if all(a in (1,3) for a in body) and r[-1]==0: return True
    alt=all(a in (0,2) for a in body) and all(body[i]!=body[i+1] for i in range(len(body)-1))
    if alt and (side[-2],side[-1]) in ((2,1),(0,0)): return True
    return False

def rword(rng,target):
    """class D letters with exactly >=target nodes (smallest overshoot possible: exactly target)"""
    while True:
        w=[]; mode=rng.randrange(5)
        while nn(w)<target:
            if mode==0: a=rng.randrange(4)
            elif mode==1: a=rng.choice([1,3]) if rng.random()<0.97 else rng.randrange(4)
            elif mode==2: a=(0 if len(w)%2 else 2) if rng.random()<0.97 else rng.randrange(4)
            elif mode==3: a=3 if rng.random()<0.9 else rng.randrange(4)
            else: a=rng.choice([0,0,1]) 
            if len(w)>=2 and a==0 and w[-1]==0 and w[-2]==0: a=1
            if nn(w)+a+1>target: a=target-nn(w)-1
            w.append(a)
        if classD(w): return w

def request(rng):
    """(word, k, t): spine node k, parts of at least 50 nodes, neither stiff"""
    while True:
        vlet=rng.choice([0,1,2,3,3,3])
        m=vlet+1
        small=rng.choice([50,50,50,51,53,60])
        big=rng.choice([50,rng.randint(120,200),rng.randint(130,330),small+rng.randint(0,40)])
        balanced=rng.random()<0.25
        if balanced: small=rng.randint(90,180); big=small+rng.randint(0,20)
        X=rword(rng,small); Y=rword(rng,big)        # X,Y read outward
        if rng.random()<0.5: X,Y=Y,X
        w=X[::-1]+[vlet]+Y; k=len(X)
        if not classD(w) or stiff(X,3) or stiff(Y,3): continue
        T=Tree(w); R=T.col.count(T.col[T.sp[k]])
        lo=rng.choice([59,3*m+47])
        hi=R-1-lo
        if hi<lo: continue
        t=rng.choice([lo,lo,hi,(lo+hi)//2,(R-1)//2,rng.randint(lo,hi)])
        if balanced: t=rng.choice([(R-1)//2,(R-1)//2-rng.randint(0,15),R//2+rng.randint(0,10)])
        return w,k,t

stats={'A':0,'B':0,'badmax':0,'fail':0,'minpiece':10**9}
def build(S,w,k,t):
    L=len(w); T=Tree(w); v=T.sp[k]
    R=T.col.count(T.col[v]); turned=False
    if 2*t>R-1: t=R-1-t; turned=True
    cR=lambda TT,i,j,c: sum(1 for u in TT.nodes(i,j) if TT.col[u]==c)
    c_R=T.col[v]
    if cR(T,k+1,L,c_R)<cR(T,0,k,c_R):
        w=w[::-1]; k=L-1-k; T=Tree(w); v=T.sp[k]; c_R=T.col[v]
    O=1-c_R
    delta=cR(T,k,L,c_R)-1-t; XO=cR(T,0,k,O)
    assert delta>=0
    outer=lambda p:(1,2) if p>=5 else (5,6)
    lab=None
    if delta<=XO-1:
        stats['A']+=1
        for o1 in outer(delta):
            lo=S.solve(T,k,L,(delta,True),(o1,True))
            if lo is not None: break
        for o2 in outer(delta):
            hi=S.solve(T,0,k,(o2,False),(delta,False))
            if hi is not None: break
        if lo is None or hi is None: return None
        lab=stack(T,[(lo,T.nodes(k,L)),(hi,T.nodes(0,k))])
    else:
        stats['B']+=1
        m=w[k]+1
        xv=T.nodes(0,k+1); xsz=sides(T,xv); cuts=[]
        for e in range(k+2,L):          # M = letters k+1..e-1, Y = e..
            if (e-1)&1!=O: continue
            MR=cR(T,k+1,e,c_R); c=t-MR
            if m+3<=c<=m+14 and nn(w[e:])>=26: cuts.append((e,c))
        assert len(cuts)>=3,("fewer than three cuts",w,k,t,cuts)
        nbad=0; chosen=None
        for e,c in cuts:
            good=None
            for d in (1,2):
                P=d+xsz[O]
                if excluded(w[k+1:e],c,True,d,True): continue
                for o in outer(P):
                    if not excluded(w[e:],P,False,o,False): good=(e,c,d,o); break
                if good: break
            if good is None: nbad+=1
            elif chosen is None: chosen=good
        stats['badmax']=max(stats['badmax'],nbad)
        if chosen is None: return None
        e,c,d,o=chosen; P=d+xsz[O]
        stats['minpiece']=min(stats['minpiece'],nn(w[k+1:e]),nn(w[e:]),nn(w[:k+1]))
        M=S.solve(T,k+1,e,(c,True),(d,True))
        for o1 in outer(c):
            X=S.solve(T,0,k+1,(o1,False),(c,False))
            if X is not None: break
        Y=S.solve(T,e,L,(P,False),(o,False))
        if M is None or X is None or Y is None:
            print("piece failed",M is None,X is None,Y is None,w,k,t,e,c,d,o); return None
        lab=stack(T,[(M,T.nodes(k+1,e)),(X,xv),(Y,T.nodes(e,L))])
    if turned:
        sz=[T.col.count(0),T.col.count(1)]
        lab={u:sz[T.col[u]]-1-p for u,p in lab.items()}
        t=R-1-t
    if not verify(T,lab) or lab[v]!=t: return None
    return len(T.col)

if __name__=="__main__":
    N=int(sys.argv[1]); seed=int(sys.argv[2])
    rng=random.Random(seed); S=Labeller(); t0=time.time(); ok=0; mn=10**9; mx=0
    for it in range(N):
        w,k,t=request(rng)
        r=build(S,w,k,t)
        if r is None: stats['fail']+=1; print("FAIL",w,k,t,flush=True)
        else: ok+=1; mn=min(mn,r); mx=max(mx,r)
        if len(S.cache)>4000: S.cache.clear()
        if it%100==99: print(it+1,ok,stats,mn,mx,round(time.time()-t0),flush=True)
    print("DONE",seed,"right",ok,"of",N,stats,"nodes",mn,mx)
