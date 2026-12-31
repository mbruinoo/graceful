"""SORTING.md: every even permutation of {0,1,2}^k from few parallel steps.  A step: a digit j and for each line in direction j a rotation 0,1,2.
Final check (own): each step is written as two base stages, whose sums are tested, and the product is compared with the wanted permutation.
Also checks the rows with 2*3^j extra edges.  Expected before the run: steps for a block of 9 at most 6; all right."""
import itertools,random,sys,time
def comp(p,q): return tuple(q[x] for x in p)          # first p then q
def inv(p):
    r=[0]*len(p)
    for i,x in enumerate(p): r[x]=i
    return tuple(r)
def even(p):
    s=set();e=0
    for x in range(len(p)):
        n=0
        while x not in s: s.add(x);x=p[x];n+=1
        e+=max(0,n-1)
    return e%2==0
# ---- blocks of 9: position 3a+b; direction 0 turns b, direction 1 turns a
G=[[(r,tuple(3*a+(b+r[a])%3 for a in range(3) for b in range(3))) for r in itertools.product(range(3),repeat=3)],
   [(r,tuple(3*((a+r[b])%3)+b for a in range(3) for b in range(3))) for r in itertools.product(range(3),repeat=3)]]
ID=tuple(range(9));par=[{ID:None}];cnt=[1]
while len(par[-1])<181440:
    L={}
    for p in par[-1]:
        for r,g in G[(len(par)-1)%2]:
            n=comp(p,g)
            if n not in L: L[n]=(p,r)
    par.append(L);cnt.append(len(L))
D=len(par)-1
def word(p):
    out=[]
    for i in range(D,0,-1): p,r=par[i][p];out.append(r)
    return out[::-1]
class Net:
    def __init__(s,k): s.k=k;s.N=3**k;s.steps=[];s.cur=tuple(range(s.N))
    def dg(s,x,j): return x//3**j%3
    def step(s,j,rot):
        """rot: dict (line = x with digit j set to 0) -> rotation"""
        s.steps.append((j,rot));w=3**j
        s.cur=tuple(x-s.dg(x,j)*w+(s.dg(x,j)+rot.get(x-s.dg(x,j)*w,0))%3*w for x in s.cur)
    def blocks(s,ja,jb,F):
        """F: base (both digits 0) -> even permutation of the block, a = digit ja, b = digit jb"""
        A,B=3**ja,3**jb;W={c:word(p) for c,p in F.items() if p!=ID}
        for i in range(D):
            rot={}
            for c,wd in W.items():
                for t in range(3): rot[c+t*(A if i%2==0 else B)]=wd[i][t]
            s.step(jb if i%2==0 else ja,rot)
def match(rows,n):
    """perfect matching: rows[i] = list of admissible columns"""
    m={}
    def go(i,seen):
        for c in rows[i]:
            if c in seen: continue
            seen.add(c)
            if c not in m or go(m[c],seen): m[c]=i;return True
        return False
    for i in range(n): assert go(i,set())
    return {i:c for c,i in m.items()}
def layers(k,pi):
    """pi = product of layers (ja,jb,{base: permutation in S9}); Hall, two digits at a time"""
    if k==1: return [(0,None,{0:pi})]
    if k==2: return [(1,0,{0:pi})]
    M=3**(k-2);A,B=k-1,k-2        # x = 9 blocks a, inner m
    # fibre permutations: first a inside each m, then m inside each a, then a inside each m
    left={(m):[None]*9 for m in range(M)};todo={m:{} for m in range(M)}
    for a in range(9):
        for m in range(M): todo[m][a]=pi[a*M+m]
    first=[None]*(9*M)
    for c in range(9):       # colour class c: one element from each m, targets with different m
        rows=[[y%M for y in todo[m].values()] for m in range(M)];mm=match(rows,M)
        for m in range(M):
            a=next(a for a,y in todo[m].items() if y%M==mm[m]);todo[m].pop(a);first[a*M+m]=c
    F1={m:tuple(first[a*M+m] for a in range(9)) for m in range(M)}
    mid=[[None]*M for _ in range(9)];F3={m:[None]*9 for m in range(M)}
    for a in range(9):
        for m in range(M): c=first[a*M+m];y=pi[a*M+m];mid[c][m]=y%M;F3[y%M][c]=y//M
    inner=[layers(k-2,tuple(mid[c])) for c in range(9)];out=[(A,B,F1)]
    for i in range(len(inner[0])): out.append((inner[0][i][0],inner[0][i][1],{c*M+b:p for c in range(9) for b,p in inner[c][i][2].items()}))
    return out+[(A,B,{m:tuple(v) for m,v in F3.items()})]
T=(0,1,2,4,3,5,6,7,8)                 # fixed transposition of a block: a=1; b=0,1
def bring(k,pts):
    """few digits that tell the places apart"""
    for r in range(1,4):
        for S in itertools.combinations(range(k),r):
            if len({tuple(x//3**j%3 for j in S) for x in pts})==len(pts): return list(S)
def three(net,a,b,c):
    """3-cycle a->b->c->a"""
    k=net.k;S=bring(k,(a,b,c));S+=[j for j in range(k) if j not in S][:2-len(S)];mv=[];P=[a,b,c]
    for j in range(k):
        if j in S: continue
        rot={x-net.dg(x,j)*3**j:-net.dg(x,j)%3 for x in P};mv.append((j,rot));net.step(j,rot);P=[x-net.dg(x,j)*3**j for x in P]
    f=list(ID);ix=lambda x:3*net.dg(x,S[1])+net.dg(x,S[0])
    for u,v in zip(P,P[1:]+P[:1]): f[ix(u)]=ix(v)
    net.blocks(S[1],S[0],{0:tuple(f)})
    for j,rot in mv[::-1]: net.step(j,{l:-r%3 for l,r in rot.items()})
def sort(k,pi):
    net=Net(k);N=3**k;odd=[]
    for ja,jb,F in layers(k,pi):
        if jb is None:          # a single digit: use the pair with the next digit
            jb=1;F2={}
            for c,p in F.items():
                r=c//3%3;q=list(F2.get(c-3*r,ID))
                for t in range(3): q[3*t+r]=3*p[t]+r
                F2[c-3*r]=tuple(q)
            F=F2
        want=net.cur;A,B=3**ja,3**jb;par_={c:0 if even(p) else 1 for c,p in F.items()}
        net.blocks(ja,jb,{c:(comp(p,T) if par_[c] else p) for c,p in F.items()})
        # now T is still to be done in the odd blocks: collect the parity digit by digit
        for i in range(k):
            if i in(ja,jb): continue
            I=3**i;H={}
            for c in [c for c in par_ if net.dg(c,i)==0]:
                e=[par_[c+t*I] for t in range(3)];e[2]=(e[0]+e[1])%2      # T in blocks 0,1 and once more in block 2: even
                if e[0] or e[1]:
                    f=list(ID)
                    for t in range(3):
                        if e[t]: f[3*t],f[3*t+1]=3*t+1,3*t
                    H[c+A]=tuple(f)                                    # plane: a' = digit i, b' = digit jb, at a = 1
                par_[c+2*I]^=e[2];par_[c]=par_[c+I]=0
            net.blocks(i,jb,H)
        l=[c for c in par_ if par_[c]];assert len(l)<=1
        odd.append((l[0]+A,l[0]+A+B) if l else None)
        net.odd_at=getattr(net,'odd_at',[])+[(len(net.steps),odd[-1])]
    # what is left: rho with cur * rho = pi, a product of at most one transposition per layer
    rho=comp(inv(net.cur),pi);assert even(rho);mv=[x for x in range(N) if rho[x]!=x];n3=0
    while 1:
        rho=comp(inv(net.cur),pi);mv=[x for x in range(N) if rho[x]!=x]
        if not mv: break
        a=mv[0];b=rho[a];c=rho[b]
        if c==a: c=next(x for x in mv if x not in(a,b))
        three(net,a,b,c);n3+=1
    return net,n3,len(odd)
def verify(net,pi):
    k=net.k;N=net.N;q=N//2;cur=list(range(N))
    for j,rot in net.steps:
        w=3**j;sg=[]
        # stage 1: digit j by d1, the others +1; stage 2: digit j by d2, the others -1; d1+d2 = rotation
        for st in(0,1):
            f=[0]*N
            for x in range(N):
                y=0
                for i in range(k):
                    d=x//3**i%3
                    if i!=j: y+=(d+(1 if st==0 else 2))%3*3**i
                l=x-x//w%3*w
                if st==1: l=sum((x//3**i%3+2)%3*3**i for i in range(k) if i!=j)
                r=rot.get(l,0)%3;d1,d2={0:(1,2),1:(2,2),2:(1,1)}[r]
                f[x]=y+(x//w%3+(d1 if st==0 else d2))%3*w
            assert sorted(x+f[x] for x in range(N))==list(range(q,3*q+1)) and len(set(f))==N,'not a stage'
            sg.append(f)
        cur=[sg[1][sg[0][x]] for x in cur]
    assert tuple(cur)==tuple(pi),'wrong permutation'
def extra(k,j):
    """W3.3 on blocks of g=3^j"""
    g=3**j;W=3**(k-j);Q=W//2;w=3**k;q=w//2;P=lambda x:sum((x//3**i%3+1)%3*3**i for i in range(k))
    C=[(Q,0),(W,Q+1)]+[(i,Q+2+i) for i in range(Q)]+[(Q+1+i,i) for i in range(Q+1)]
    E=[(X*g+x,Y*g+sum((x//3**i%3+1)%3*3**i for i in range(j))) for X,Y in C for x in range(g)];up={};dn={}
    for x,y in E: dn[x]=dn.get(x,0)+1;up[y]=up.get(y,0)+1
    assert sorted(x+y for x,y in E)==list(range(q,q+w+2*g)) and dn=={x:1 if x<w else 2 for x in range(w+g)} and up=={y:2 if y<g else 1 for y in range(w+g)}
    assert sorted(p+P(p-g) for p in range(g,w+g))==list(range(q+g,q+g+w))
    assert all(dict_[0]==dict_[1] for dict_ in [sorted(x for x,y in E if y==t) and (min(x for x,y in E if y==t)+g,max(x for x,y in E if y==t)) for t in range(min(g,9))])
if __name__=='__main__':
    print('blocks of 9: even permutations reached after 0,1,2,... steps:',cnt,'so D =',D)
    n=0
    for k in range(1,7):
        for j in range(k): extra(k,j);n+=1
    print('rows with 2*3^j extra edges: k = 1..6, all j: %d right'%n)
    R=random.Random(1)
    for k,t in((2,40),(3,40),(4,20),(5,6),(6,2)):
        mx=m3=ly=0;t0=time.time()
        for a in range(t):
            p=list(range(3**k))
            if a%4==1: x=R.sample(p,min(4,len(p)));p[x[0]],p[x[1]],p[x[2]],p[x[3]]=x[1],x[0],x[3],x[2]
            elif a%4==2: p=p[::-1]
            else: R.shuffle(p)
            if not even(p): p[0],p[1]=p[1],p[0]
            net,n3,l=sort(k,tuple(p));verify(net,p);mx=max(mx,len(net.steps));m3=max(m3,n3);ly=max(ly,l)
        print('k=%d: %d permutations right; at most %d steps (steps/k^2 = %.1f), %d layers, %d 3-cycles at the end; %.0f s'%(k,t,mx,mx/k**2,ly,m3,time.time()-t0),flush=True)
