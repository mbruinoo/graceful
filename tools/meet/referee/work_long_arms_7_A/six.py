# Referee A: LONG_ARMS_6 sections 2 and 3, the rule written from the text alone, exact fractions, and an independent
# checker of page three's rough-labelling conditions (matching of cut edges to boundaries).
from fractions import Fraction as Fr
from functools import lru_cache
import random, sys
# N = ('e', s) or ('j', w, X, Y)
def size(N): return N[1] if N[0]=='e' else size(N[2])+size(N[3])+N[1]
def height(N): return 0 if N[0]=='e' else 1+max(height(N[2]),height(N[3]))
# labelling = (blocks, edges, rootblock, rootend). block = [len, {end: (offset, free)}, isJ]
def copy(L): b,e,r,re=L; return ([[x[0],dict(x[1]),x[2]] for x in b],list(e),r,re)
# edges hold block objects so that insertions keep them valid
def mk(length,ends,J=False): return [length,ends,J]
def pos(blocks):
    p=[0]
    for b in blocks:p.append(p[-1]+b[0])
    return p
def idx(blocks,b): return next(i for i,x in enumerate(blocks) if x is b)
def endstretch(s,t):     # root on top at t; returns (blocks, edges[(a,ea,b,eb,boundary_block_below)], rootblock, 0)
    if t==s:
        A=mk(s,{0:(s,False),1:(Fr(0),False)}); return ([A],[],A,0)
    if not 0<t<s or t==s/2: return None
    A=mk(t,{0:(t,False)}); B=mk(s-t,{1:(Fr(0),False)})
    if t>s/2: A[1][1]=(2*t-s,True); B[1][0]=(s-t,False)
    else: A[1][1]=(Fr(0),False); B[1][0]=(t,True)
    return ([A,B],[(A,1,B,0,A)],A,0)
def margins_ok(L,m):
    return all(not f or m<=o<=b[0]-m for b in L[0] for o,f in b[1].values())
@lru_cache(None)
def build(N,t,mu_above):
    """root on top at t, open gap, free ends >= mu_above inside"""
    if t<0 or t>size(N): return None
    m=mu_above
    if N[0]=='e':
        L=endstretch(N[1],t); return L if L and margins_ok(L,m) else None
    w=N[1]
    for P,F in ((N[2],N[3]),(N[3],N[2])):
        for above in (True,False):
            tp=t-w if above else t-size(F)-w
            x=size(P)-tp+w if above else size(F)-tp
            if not 0<=tp<=size(P): continue
            Fl=freeroot(F,x,m+w)
            if Fl is None: continue
            Pl=build(P,tp,m+w)
            if Pl is None: continue
            L=join(Pl,Fl,w,above)
            if L and margins_ok(L,m): return L
    return None
def freeroot(F,x,m):
    if F[0]=='e':
        s=F[1]
        if not m<=x<=s-m: return None
        A=mk(s,{0:(x,True),1:(Fr(0),False)}); return ([A],[],A,0)
    wf=F[1]; L=build(F,x+wf/2,m)
    if L is None or wf/2<m: return None
    L=deep(L); b,e,r,re=L; r[1][re]=(wf/2,True); return (b,e,r,re)
def deep(L):
    b,e,r,re=L; new={id(x):[x[0],dict(x[1]),x[2]] for x in b}
    return ([new[id(x)] for x in b],[(new[id(a)],ea,new[id(c)],ec,new[id(k)]) for a,ea,c,ec,k in e],new[id(r)],re)
def join(Pl,Fl,w,above):
    Pb,Pe,A,Ar=deep(Pl); Fb,Fe,Fr_,Fre=deep(Fl)
    iA=idx(Pb,A)
    u=mk(Fr(0),{0:(Fr(0),False),1:(Fr(0),False),2:(Fr(0),False)},True)
    R=mk(w,{0:(w,False),1:(Fr(0),False)})          # end 0 = new root (top), end 1 = next to u
    edges=[]
    for a,ea,c,ec,k in Pe:
        ia,ic,ik=idx(Pb,a),idx(Pb,c),idx(Pb,k)
        if min(ia,ic)<=iA<max(ia,ic):
            free=[(b_,e_) for b_,e_ in ((a,ea),(c,ec)) if b_[1][e_][1]]
            if not free: return None             # gap not open
            b_,e_=free[0]; o,_=b_[1][e_]; b_[1][e_]=(o+(w if ik>=iA else -w),True)
            if ik==iA: k=R
        edges.append((a,ea,c,ec,k))
    line=Pb[:iA+1]+[u,R]+Pb[iA+1:]
    edges+=[(A,Ar,u,0,A),(u,1,R,1,u)]
    if above:
        top=line[-1]; line=line+Fb; edges.append((u,2,Fr_,Fre,top))
    else:
        top=Fb[-1]; line=Fb+line; edges.append((u,2,Fr_,Fre,top))
    return (line,edges+Fe,R,0)
def verify(L,N,t,mu):
    blocks,edges,R,re=L; p=pos(blocks); n=len(blocks)
    assert p[-1]==size(N) and p[idx(blocks,R)+1]==t, 'root position'
    assert len(edges)==n-1
    cand=[]
    degree={}
    for a,ea,c,ec,_ in edges:
        ia,ic=idx(blocks,a),idx(blocks,c)
        if ia>ic: a,ea,c,ec,ia,ic=c,ec,a,ea,ic,ia
        x=p[ia]+a[1][ea][0]; y=p[ic]+c[1][ec][0]
        for b_,e_ in ((a,ea),(c,ec)):
            o,f=b_[1][e_]
            if f: assert mu<=o<=b_[0]-mu,'margin'
            else: assert o in (0,b_[0]),'pin not at rim'
            degree[(id(b_),e_)]=degree.get((id(b_),e_),0)+1
        mid=(x+y)/2
        both=not a[1][ea][1] and not c[1][ec][1]
        if both:
            assert x==y==mid,'pinned pair apart'
            assert sum(not blocks[i][2] for i in range(ia+1,ic))==0 or all(blocks[i][0]==0 for i in range(ia+1,ic))
            assert ic-ia==1 or (ic-ia==2 and blocks[ia+1][2] and not a[2] and not c[2]),'condition 1'
        cand.append([k for k in range(ia,ic) if p[k+1]==mid])
    assert all(v==1 for v in degree.values())
    match={}
    def aug(e,seen):
        for k in cand[e]:
            if k in seen: continue
            seen.add(k)
            if k not in match or aug(match[k],seen): match[k]=e;return True
        return False
    for e in range(len(edges)): assert aug(e,set()),('no boundary for edge',cand[e])
    for b in blocks:
        if b[2]: continue
        used=[(o,f) for (i,e),_ in degree.items() if i==id(b) for o,f in [b[1][e]]]
        assert sum(f for o,f in used)<=1,'condition 2'
        pins=[o for o,f in used if not f]
        assert len(pins)<2 or set(pins)=={0,b[0]},'condition 3'
    # open gap above the root block
    iR=idx(blocks,R)
    for a,ea,c,ec,_ in edges:
        if min(idx(blocks,a),idx(blocks,c))<=iR<max(idx(blocks,a),idx(blocks,c)): assert a[1][ea][1] or c[1][ec][1],'not open'
def rnd(rng,a,b,D=1000): return a+(b-a)*Fr(rng.randrange(D+1),D)
def randomtree(rng,h,extreme):
    ell=Fr(1); W=ell/(100*8**h)
    def mktree(hh,wmin):
        if hh==0: return ('e', ell if extreme and rng.random()<.6 else rnd(rng,ell,3*ell))
        cap=W/8**(hh-1)          # leaves room for the 8x steps below
        w=(wmin if extreme else rnd(rng,wmin,min(cap,4*wmin)))
        for _ in range(4000):
            h1=hh-1; h2=rng.randrange(hh) if rng.random()<.6 else hh-1
            X=mktree(h1,8*w); Y=mktree(h2,8*w)
            if size(X)>size(Y): X,Y=Y,X
            r=size(Y)/size(X)
            if r>Fr(29,10) and Y[0]=='e' and X[0]=='e': continue
            if r>Fr(29,10):
                # make end branches longer to balance
                if X[0]=='e': X=('e',size(Y)/(rnd(rng,Fr(1),Fr(29,10))))
                else: continue
            if X[0]=='e' and X[1]<ell: continue
            return ('j',w,X,Y)
        raise RuntimeError('no tree')
    return mktree(h,W/8**(h-1) if rng.random()<.5 else W/8**h)
def conditions(N,W):
    if N[0]=='e': assert N[1]>=1; return
    assert N[1]<=W
    a,b=size(N[2]),size(N[3]); assert max(a,b)/min(a,b)<=Fr(29,10)
    for X in N[2:]:
        if X[0]=='j': assert X[1]>=8*N[1]
        conditions(X,W)
def minw(N): return 10**9 if N[0]=='e' else min(N[1],minw(N[2]),minw(N[3]))
if __name__=='__main__':
    rng=random.Random(int(sys.argv[1])); trees=int(sys.argv[2]); hmax=int(sys.argv[3]); samples=int(sys.argv[4])
    res={}
    for it in range(trees):
        h=1+it%hmax; N=randomtree(rng,h,it%2==0); conditions(N,W if False else Fr(1,100*8**h)); mu=minw(N)/20; W=Fr(1,100*8**h); S=size(N); fail=0
        build.cache_clear()
        for k in range(samples):
            t=S*Fr(rng.randrange(1,10**6),10**6) if k%3 else rng.choice((Fr(0),S,S/2,S*Fr(1,3),Fr(1,2),W*rng.randrange(1,40),S-W*rng.randrange(1,40)))
            L=build(N,t,mu)
            if L is None:
                if k%3: fail+=1
            else: verify(L,N,t,mu)
        frac=fail/(samples-(samples+2)//3); beta=frac*float(S); bound=float(11*8**h*W)
        r=res.setdefault(h,[0,0,0]); r[0]+=1; r[1]=max(r[1],beta/bound); r[2]=max(r[2],frac)
    for h in sorted(res): print('height %d: %d trees, largest measured missing length / claimed bound %.3f, largest missing fraction %.5f'%(h,res[h][0],res[h][1],res[h][2]))
