"""Sections 6 and 7 of theoremG_B.md: the nodes put back at loose nodes, with helpers; then loose piles used up.
Own code, written from the page. Everything in coordinates: a number is ('L',j)=a+j or ('H',j)=b-j, a length ('L',j)=j or ('H',j)=Q-j.
usage: loose_B.py RUNS"""
import random, sys
from collections import Counter
RUNS=int(sys.argv[1]); rnd=random.Random(11); Q=4*10**12
def num(ref,p): return p if ref=='a' else Q+p            # minus a
def depth(x): return ('L',x) if 2*x<Q else ('H',Q-x)
# ---------------------------------------------------------------- putting back
def height(t): return 1+max(map(height,t)) if t else 0
def size(t): return 1+sum(map(size,t))
def rtree(n):                                            # random branch with n nodes, as nested lists
    nodes=[[]]
    for _ in range(n-1): c=[]; rnd.choice(nodes[-6:] if rnd.random()<.5 else nodes).append(c); nodes.append(c)
    return nodes[0]
def leftout(loose):                                      # children left out: even if loose, else rule (2)
    L=[rtree(rnd.choice([1,1,1,2,3,5,9,14])) for _ in range(rnd.randint(0,7))]
    if len(L)%2 and (loose or max(map(height,L))<2): L.pop()
    return L
def putback(run):
    I=4*rnd.randint(50,400); k=rnd.randint(4,12); kept=[]; used=set()
    def coord(c):
        while True:
            p=4*rnd.randint(-I//8,I//8)+c
            if p and p not in used and -p not in used: used.add(p); return p
    helpers={c:[coord(c) for _ in range(rnd.randint(2,3))] for c in (1,2,3)}
    for c in (1,2,3):
        for p in helpers[c]: kept.append((p,'a',leftout(True)))
    for _ in range(k): c=rnd.randrange(4); kept.append((coord(c),rnd.choice('ab'),leftout(c>0)))
    nu=sum(size(t) for _,_,L in kept for t in L); Z=4000*(2*nu+I+1); inp=Counter(); out=Counter(); sizes=set(); hl=0; stat=Counter()
    def ref(p): return 'a' if p>0 else 'b'
    def edge(x,y): out[depth(abs(num(*x)-num(*y)))]+=1
    def choose(forms,sgn,p,step=4):
        for _ in range(5000):
            x=sgn*step*rnd.randint(1,Z//(64*step)); F=[f(x) for f in forms]; A=[abs(f) for f in F]
            if min(A)<=4*I or max(A)>Z: continue
            bad=set()
            for s in A: bad|={s,2*s,4*s}|({s//2} if s%2==0 else set())|({s//4} if s%4==0 else set())
            if any(s*q in sizes for s in A for q in (1,2,4)) or any(s%q==0 and s//q in sizes for s in A for q in (2,4)): continue
            if any(A[i]*q==A[j] for i in range(len(A)) for j in range(len(A)) for q in (1,2,4) if i!=j): continue
            return x,F
        raise SystemExit('no choice')
    def new(p,parent):
        assert abs(p) not in sizes,'size twice'
        sizes.add(abs(p)); inp[depth(num(ref(p),p))]+=1; edge((ref(p),p),parent); return (ref(p),p)
    todo=[(r,p,L) for p,r,L in kept]
    while todo:
        r,p,L=todo.pop(0); P=(r,p); L=sorted(L,key=size,reverse=True); s=1 if p>0 else -1
        if p%4 and (abs(p)<=I//2+4 and (p in used)):             # loose and old
            assert len(L)%2==0
            big=[t for t in L if t]; small=[t for t in L if not t]
            while len(big)>=2:
                t,u=big.pop(),big.pop(); eta=rnd.choice([e for e in helpers[p%4] if e not in (p,-p)])
                x,_=choose([lambda x:x,lambda x:p-x,lambda x:p-eta-x,lambda x:eta+x],s,p); E=('a',eta)
                assert x%4==0 and (p-eta-x)%4==0
                todo+=[(*new(x,P),t),(*new(p-eta-x,P),u)]; new(p-x,E); new(eta+x,E); hl+=2; stat['two branches with a helper']+=1
            if big: x,_=choose([lambda x:x,lambda x:p-x],s,p); todo.append((*new(x,P),big.pop())); new(p-x,P); small.pop(); stat['branch and leaf']+=1
            while small: small.pop(); small.pop(); x,_=choose([lambda x:x,lambda x:p-x],s,p); new(x,P); new(p-x,P)
            continue
        if len(L)%2:
            T=[t for t in L if height(t)>=2]
            if T:
                t=T[0]; L.remove(t); u=max(t,key=height); w=max(u,key=height); x,_=choose([lambda x:x,lambda x:p-x,lambda x:p-2*x],s,p); stat['path of three']+=1
                X=new(x,P); Y=new(p-x,X); V=new(p-2*x,Y)
                todo+=[(*X,[c for c in t if c is not u]),(*Y,[c for c in u if c is not w]),(*V,w)]
            else:                                                 # a half, only leaves below
                t=L.pop(0); assert p%4==0 and abs(p)>4*I; stat['half']+=1; X=new(p//2,P)
                if len(t)%2: new(p//4,X); t=t[1:]
                for _ in range(len(t)//2): x,_=choose([lambda x:x,lambda x:p//2-x],s,p//2); new(x,X); new(p//2-x,X)
        while L: t,u=L.pop(),L.pop(); x,_=choose([lambda x:x,lambda x:p-x],s,p); todo+=[(*new(x,P),t),(*new(p-x,P),u)]
    for C in (inp,out):
        assert max(C.values(),default=0)<=1
        assert sorted(d for _,d in C)==sorted(sizes),'a depth with no input or no output'
    assert all(I<=s<=Z for s in sizes) and hl<=2*sum(1 for _,_,L in kept for t in L if t)
    return nu,stat
# ---------------------------------------------------------------- loose piles
def arrows(D):
    """tails in 0..p, heads = tail - d, different mod p+1 (M. Hall's method)"""
    p=len(D); m=p+1; free=set(range(m)); at={}            # at[tail]=(index)
    steps=0
    for k,d in enumerate(D):
        it=iter(free); u=next(it); v=next(it); e=-d; idx=k
        while True:
            x=(u-e)%m; steps+=1
            if x not in at: at[x]=idx; free.discard(u); break
            j=at[x]; w=(x-D[j])%m; at[x]=idx; free.discard(u); free.add(w)
            idx=j; e=-D[j]; u=v; v=w                      # now place j with free heads v,w
    return at,steps
def usepiles(run):
    mu=rnd.randint(5,40); W4=4*mu*rnd.randint(1,6); M=4*W4+4*rnd.randint(1,50); don=Counter(); gone=Counter(); tot=0
    for role in 'HL':
        D=[]
        for _ in range(rnd.randint(1,8)): D+=[rnd.randint(-W4,W4)]*rnd.choice([1,2,7,60,800,rnd.randint(1,6000)])
        rnd.shuffle(D); p=len(D); tot+=p; at,_=arrows(D); assert len(at)==p
        I=set();O=set()
        for i,k in at.items():
            d=D[k]; i+=M+W4; par=('b',d) if role=='H' else ('a',d)
            for x in ((i,Q-(i-d)) if role=='H' else (i,Q-(i-d))):      # the two leaves: inputs L_i and H_(i-d)
                l=abs(x-num(*par)); assert depth(x) not in I and depth(l) not in O; I.add(depth(x)); O.add(depth(l)); gone[par]+=1
        end=M+p+2*W4; rng=range(M,end+1)
        for s in 'LH':                                                  # donors inside each remainder, reverse order
            t=s if role=='H' else ('H' if s=='L' else 'L')
            a=[j for j in rng if (s,j) not in I]; b=[j for j in rng if (t,j) not in O]; assert a==b,'not the same depths'
            for e in range(4):
                for c in range(0,(end-M)//4+2,mu+1):
                    B=[j for j in a if j%4==e and c<=(j-M)//4<=c+mu]
                    for j,l in zip(B,reversed(B)):
                        off=(j-l) if s=='L' else (l-j); par=('a',off) if s==t else ('b',off); x=j if s=='L' else Q-j
                        ln=abs(x-num(*par)); assert abs(off)<=4*mu and off%4==0 and depth(ln)==(t,l); I.add((s,j)); O.add((t,l)); don[par]+=1
        assert all((s,j) in I and (s,j) in O for s in 'LH' for j in rng) and len(I)==len(O)==2*len(rng)
        M=end+1
    return tot,max(don.values(),default=0),(W4//(4*mu))
st=Counter(); N=0
for r in range(RUNS): nu,s=putback(r); N+=nu; st+=s
print('put back:',RUNS,'cases,',N,'nodes,',dict(st))
res=[usepiles(r) for r in range(RUNS)]
print('loose piles:',RUNS,'cases of two blocks,',sum(x[0] for x in res),'pairs; a donor spends at most',max(x[1] for x in res),'; bound 64r+80 kept:',all(x[1]<=64*x[2]+80 for x in res))
