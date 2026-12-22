"""Referee B: own builder and whole-tree checks. A piece = (A,Bs): nodes of x's colour / other colour, both outermost first.
usage: build_B.py table seed seconds what     what = slots | arms4 | arms5 | grow | growany | growtight"""
import sys,random,time
sys.setrecursionlimit(10**6)
T={};X={};E=12
for l in open(sys.argv[1] if len(sys.argv)>1 else "/dev/null"):
    a,b=l.split('|');d=list(map(int,b.split()));f=a.split()
    if f[0]=='X': X[f[1],int(f[2])]=d
    else: T.setdefault(f[0],{})[int(f[1]),int(f[2])]=d
nn=lambda w:sum(1+int(c) for c in w)
def col(w):
    r=[]
    for i,c in enumerate(w): r+=[i%2]+[1-i%2]*int(c)
    return r
def side(w): return col(w).count(0)
def split(w,d,off):
    c=col(w);u=sorted(range(len(d)),key=lambda z:-d[z]);return [off+z for z in u if c[z]==0],[off+z for z in u if c[z]==1]
memo={}
def line(w,t):
    """piece with first node on slot t, node numbers from 0 along the word"""
    if (w,t) in memo: return memo[w,t]
    L=side(w);r=None
    if 0<=t<L:
        r=raw(w,t)
        if r is None:
            r=raw(w,L-1-t)
            if r: r=(r[0][::-1],r[1][::-1])
    if len(memo)>200000: memo.clear()
    memo[w,t]=r;return r
def raw(w,t):
    if nn(w)<=E:
        for (s,e),d in T[w].items():
            if s==t: return split(w,d,0)
        return None
    if (w,t) in X: return split(w,X[w,t],0)
    k=len(w);off=[0]
    for c in w: off.append(off[-1]+1+int(c))
    if t==0:
        A,Bn=[],[]
        for i in range(k):
            lv=[off[i]+1+j for j in range(int(w[i]))]
            if i%2==0: A.append(off[i]);Bn+=lv
            else: Bn.append(off[i]);A+=lv
        return A,Bn
    D=[[{} for _ in range(4)] for _ in range(k)]
    for z in range(4): D[0][z][z]=None
    def chain(c,z,e):
        P=[]
        while c: j,a=D[c][z][e];P.append((j,c,a,e));c,e=j,a
        A,Bn=[],[]
        for j,c,a,e in reversed(P):
            u,v=split(w[j:c],T[w[j:c]][a,e],off[j])
            if j%2: u,v=v,u
            A+=u;Bn+=v
        return A,Bn
    cn=[0,0]
    for c in range(1,k):
        i=c-1;cn[i%2]+=1;cn[1-i%2]+=int(w[i])
        for i in range(c-1,-1,-1):
            if off[c]-off[i]>E: break
            for (a,e) in T[w[i:c]]:
                for z in range(4):
                    if a in D[i][z]: D[c][z].setdefault(e,(i,a))
        z=cn[0]-1-t
        if z>14: break
        for zz,tur in ((z,1),(t,0)):
            if not 0<=zz<4: continue
            for e in list(D[c][zz]):
                n=line(w[c:],cn[(c-1)%2]-1-e if tur else e)
                if n:
                    A,Bn=chain(c,zz,e)
                    if tur: A,Bn=A[::-1],Bn[::-1]
                    u,v=[[q+off[c] for q in s] for s in n]
                    if c%2: u,v=v,u
                    return A+u,Bn+v
    return None
def edges(w,off,p):
    R=[]
    for c in w:
        if p is not None: R.append((p,off))
        for j in range(int(c)): R.append((off,off+1+j))
        p=off;off+=1+int(c)
    return R
def check(order,Ed,throat=None):
    n=len(order);pos={u:i for i,u in enumerate(order)}
    if len(pos)!=n or sorted(pos)!=list(range(n)) or len(Ed)!=n-1: return False
    if sorted(abs(pos[a]-pos[b]) for a,b in Ed)!=list(range(1,n)): return False
    if throat is not None and any((pos[a]<throat)==(pos[b]<throat) for a,b in Ed): return False
    f=list(range(n))
    def g(x):
        while f[x]!=x: f[x]=f[f[x]];x=f[x]
        return x
    for a,b in Ed:
        if g(a)==g(b): return False
        f[g(a)]=g(b)
    return True
def rw(k,first,rng,mx=2,need=0):
    """k letters, first: 1 = first letter may carry leaves; at least need leaves"""
    pr=rng.choice([(1,1,1),(8,1,1),(1,8,1),(1,1,8),(1,0,0),(0,1,0),(0,0,1),(1,0,1)])
    w=[rng.choices((0,1,2),pr)[0] if (i%2==0)==bool(first) else 0 for i in range(k)]
    F=[i for i in range(k) if (i%2==0)==bool(first)]
    while sum(w)<need:
        i=rng.choice(F);w[i]=min(2,w[i]+1)
    return ''.join(map(str,w))
def swallow(A,Bn,v,w,n0):
    """hang arm w on v (sides A,Bn outermost first): arm goes into the throat. returns new sides or None"""
    if v in Bn: r=swallow(Bn,A,v,w,n0);return r and (r[1],r[0])
    d=len(A)-1-A.index(v);l=line(w,d)
    return l and (A+[q+n0 for q in l[1]],Bn+[q+n0 for q in l[0]])
def wrap(order,v,w):
    """hang arm w on v in ANY graceful line: the old line goes into the throat of the arm (x at depth = position of v, from one end or the other)"""
    N=len(order)
    for o in (order,order[::-1]):
        l=line(w,side(w)-1-o.index(v))
        if l: return [q+N for q in l[1]]+o+[q+N for q in l[0]][::-1]
    return None
if __name__=='__main__':
    seed=int(sys.argv[2]);S=float(sys.argv[3]);what=sys.argv[4];rng=random.Random(seed);t0=time.time();N=fail=wrong=0;big=0;ex=[]
    while time.time()-t0<S:
        if what=='slots':
            w=rw(rng.choice([rng.randint(9,30),rng.randint(9,120)]),rng.randint(0,1),rng)
            if nn(w)<11: continue
            L=side(w)
            for t in rng.sample(range(L),min(L,12)):
                if 2*t==L-1: continue
                N+=1;l=line(w,t);big=max(big,nn(w))
                if not l: fail+=1;ex.append((w,t));continue
                wrong+=not(l[0].index(0)==t and check(l[0]+l[1][::-1],edges(w,0,None),L))
        elif what in('arms4','arms5'):
            K=4 if what=='arms4' else 5;ar=[]
            for _ in range(K):
                k=rng.choice([10,11,12,13]) if K==4 else rng.choice([14,15,16,17])
                if rng.random()<.4: k=rng.randint(k,40)
                ar.append(rw(k,0,rng,need=6 if K==4 else k//2+7))
            if rng.random()<.3: ar=[ar[0]]*K
            ar[1:]=sorted(ar[1:],key=lambda w:len(w)//2);v0=str(rng.randint(0,2));w=v0+ar[0];good=False
            Ed=edges(w,0,None);n=nn(w);E2=list(Ed);m=n
            for a in ar[1:]: E2+=edges(a,m,0);m+=nn(a)
            for t in range(K+2):
                l=line(w,side(w)-1-t)
                if not l: continue
                A,Bn=l;n1=n;ok=True
                for a in ar[1:-1]:
                    r=swallow(A,Bn,0,a,n1)
                    if not r: ok=False;break
                    A,Bn=r;n1+=nn(a)
                if not ok: continue
                a=ar[-1];mm=nn(a);d=len(A)-1-A.index(0)
                for s in (d,mm-1-d):
                    l=line(a,s) if 0<=s<side(a) else None
                    if l:
                        o=[q+n1 for q in l[0]+l[1][::-1]]
                        if s==d: o=o[::-1]            # x must be at position mm-1-d from v's side
                        wrong+=not check(A+o+Bn[::-1],E2);good=True;break
                if good: break
            N+=1;big=max(big,m);fail+=not good
            if not good: ex.append((v0,ar))
        else:
            # grow: factor 4 or o>=N, into the throat ; growany: host = any graceful line, wrapped, o>=N+1 ; growtight: o even >= (N+1)/2, wrapped
            if what=='grow': w=rw(rng.randint(2,7),rng.randint(0,1),rng);
            else: w=None
            if w:
                L=[t for t in range(side(w)) if line(w,t)];A,Bn=line(w,rng.choice(L));Ed=edges(w,0,None);order=A+Bn[::-1]
            else:                                 # random graceful line of a random tree, mostly without a throat: one bracket per length
                m=rng.randint(2,9);
                while True:
                    P=[(a,a+l) for l in range(1,m) for a in [rng.randint(0,m-1-l)]]
                    if check(list(range(m)),P): break
                order=list(range(m));Ed=P
            steps=0;lim=rng.choice([600,1500])
            while len(order)<lim:
                M=len(order);v=rng.randrange(M);f=rng.randint(0,1)
                o=M if what=='grow' else M+1
                if what=='growtight': o=(M+1)//2; o+=(o%2)+1; o=(M+2)//2; o+=o%2
                z='';
                while side(z)<o or nn(z)<11 or (what=='growtight' and side(z)%2): z+=str(rng.choice((0,1,2))) if (len(z)%2==0)==bool(f) else '0'
                if what=='grow':
                    r=swallow(A,Bn,v,z,M) or None
                    if not r: r=swallow(A[::-1],Bn[::-1],v,z,M)
                    if r: A,Bn=r;order=A+Bn[::-1]
                    else: order=None
                else: order=wrap(order,v,z)
                N+=1
                if not order: fail+=1;ex.append((what,M,z));break
                Ed=Ed+edges(z,M,v);wrong+=not check(order,Ed,len(A) if what=='grow' else None);big=max(big,len(order))
    print(f'{what:9s} seed {seed}: cases {N}, no line {fail}, wrong {wrong}, largest {big} nodes',ex[:3])
