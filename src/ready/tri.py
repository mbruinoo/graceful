# tri.py : the one skeleton with 5 nodes that needs clean sets of up to 6 leaves: v with hubs A, B and an arm p, C.  Leaf numbers (A,B,C) = (odd, odd, even).
# Every line gives directions (even numbers of leaves on each hub), halved; every part of them that extends to a basis of whole numbers gives one cone; so do three directions with determinant 2 or 3, with a condition on remainders, and z3 checks the cover.
import sys,re,itertools,subprocess,time,os,random; sys.path.insert(0,'src/ready'); from skel import *; import z3
code='(()()[()])'; K,p=tree(code); free=[1,2,4]; W='src/ready/out/tri.txt'
def gens(x):
    w=x.split();y=int(w[-1]);X=[int(a.split(':')[0]) for a in w[:-1]];L=[[int(q) for q in a.split(':')[1].split(',')] if a[-1]!=':' else [] for a in w[:-1]]
    n=5;E=[(X[u],X[v]) for u in range(n) for v in K[u]]+[(X[u],q) for u in range(n) for q in L[u]]+[(X[p],y)]; N=len(E); B=[None]*(N+1)
    assert sorted(X+[q for l in L for q in l]+[y])==list(range(N+1)) and sorted(abs(a-b) for a,b in E)==list(range(1,N+1))
    for a,b in E: B[abs(a-b)]=(min(a,b),max(a,b))
    e=abs(y-X[p]); assert all((B[l][0]<y<B[l][1])==(l>e) for l in range(1,N+1))
    A=[(q,abs(q-X[u]),u) for u in free for q in L[u]]
    val=[sum(((B[l][0]<q<B[l][1])-(e<l)+1)*8**l for l in range(1,N+1)) for q,e,u in A]; one=sum(8**l for l in range(1,N+1))   # digits 0,1,2 stand for -1,0,1
    V=set(); n=len(A)
    pairs={}
    for i in range(n):
        if val[i]==one: V.add(tuple(int(A[i][2]==u) for u in free))
        for j in range(i): pairs.setdefault(val[i]+val[j],[]).append((i,j))
    d=lambda D: tuple(sum(A[i][2]==u for i in D) for u in free)
    for D in pairs.get(2*one,[]): V.add(d(D))
    for i in range(n):
        for D in pairs.get(3*one-val[i],[]):
            if i not in D: V.add(d(D+(i,)))
    for t,Ds in pairs.items():
        for D in Ds:
            for F in pairs.get(4*one-t,[]):
                if not set(D)&set(F): V.add(d(D+F))
    if n<=27:   # sets of 5 and 6
        tr={}
        for i in range(n):
            for j in range(i):
                for k in range(j): tr.setdefault(val[i]+val[j]+val[k],[]).append((i,j,k))
        for t,Ds in tr.items():
            for F in pairs.get(5*one-t,[]):
                for D in Ds[:50]:
                    if not set(D)&set(F): V.add(d(D+F))
            R=tr.get(6*one-t)
            if R and t<=3*one:
                for D in Ds[:40]:
                    for F in R[:40]:
                        if not set(D)&set(F): V.add(d(D+F))
    G=set()
    for a in V: G.add(a if all(q%2==0 for q in a) else tuple(2*q for q in a))
    for a,b in itertools.combinations(V,2):
        s=tuple(q+r for q,r in zip(a,b))
        if all(q%2==0 for q in s): G.add(s)
    G={tuple(q//2 for q in g) for g in G}
    G={g for g in G if not any(h!=g and all(b<=a for a,b in zip(g,h)) and tuple(a-b for a,b in zip(g,h)) in G for h in G)}
    return tuple(len(L[u]) for u in free),G
def det(M): return M[0][0]*(M[1][1]*M[2][2]-M[1][2]*M[2][1])-M[0][1]*(M[1][0]*M[2][2]-M[1][2]*M[2][0])+M[0][2]*(M[1][0]*M[2][1]-M[1][1]*M[2][0])
def inv(M): # columns are the directions, det 1 or -1
    D=det(M); c=lambda i,j:(M[(i+1)%3][(j+1)%3]*M[(i+2)%3][(j+2)%3]-M[(i+1)%3][(j+2)%3]*M[(i+2)%3][(j+1)%3]); s=1 if D>0 else -1; return [[c(j,i)*s for j in range(3)] for i in range(3)],abs(D)   # whole numbers; true inverse = this / |det|
U=[(1,0,0),(0,1,0),(0,0,1)]
def simp(G):
    G=sorted(G); out=[]
    for k in (3,2,1,0):
        for g in itertools.combinations(G,k):
            for f in itertools.combinations(U,3-k):
                M=[list(r) for r in zip(*(g+f))]
                if abs(det(M))==1:
                    if any(set(g)<=set(o[2]) for o in out): break
                    out.append((inv(M),k,g)); break
    for g in itertools.combinations(G,3):
        M=[list(r) for r in zip(*g)]
        if abs(det(M)) in (2,3): out.append((inv(M),3,g))
    return out
class Tri:
    def __init__(s): s.C=[]; s.seen=set()
    def add(s,x):
        a,G=gens(x)
        if (a[0]%2,a[1]%2,a[2]%2)!=(1,1,0): return
        for sw in (0,1):
            f=(lambda t:(t[1],t[0],t[2])) if sw else (lambda t:t)
            b=f(a); H=frozenset(f(g) for g in G)
            if (b,H) in s.seen: continue
            s.seen.add((b,H)); s.C+=[(b,I,k,g,x) for I,k,g in simp(H)]
    def conds(s,c,X):
        b,I,k,g,_=c; h=[(X[i]-(b[i]-U0[i])//2) for i in range(3)]   # X counts halves: value = U0 + 2 X
        I,m=I; r=[sum(I[i][j]*h[j] for j in range(3)) for i in range(3)]
        return [r[i]>=0 for i in range(k)]+[r[i]==0 for i in range(k,3)]+([r[i]%m==0 for i in range(3)] if m>1 else [])
    def hole(s,box=None):
        X=[z3.Int(f'x{i}') for i in range(3)]; Z=z3.Optimize() if box else z3.Solver(); Z.set('timeout',30000)
        for q in X: Z.add(q>=0)
        for c in s.C: Z.add(z3.Not(z3.And(*s.conds(c,X))))
        r=Z.check(); 
        return (r,None) if r!=z3.sat else (r,tuple(U0[i]+2*Z.model()[X[i]].as_long() for i in range(3)))
    def grid(s,top):
        n=(top+2)//2
        if getattr(s,'n',0)!=n: s.n=n; s.g=np.zeros((n,n,n),bool); s.f=np.zeros((n,n,n),bool); s.k=0; s.ax=np.indices((n,n,n))
        for c in s.C[s.k:]:
            g=np.ones((n,n,n),bool)
            for t in s.conds(c,s.ax): g&=t
            s.g|=g
            if c[2]==3: s.f|=g
        s.k=len(s.C)
        return [tuple(int(q)*2+u for q,u in zip(r,U0)) for r in np.argwhere(~s.g)]
U0=(1,1,2); TOP=int(os.environ.get('TOP','40'))
def full(T,tried,m=16):   # small places not yet inside a cone with three directions
    P=[tuple(int(q)*2+u for q,u in zip(r,U0)) for r in np.argwhere(~T.f)]; P=[q for q in P if q[0]<=q[1] and sum(q)<=34]; P.sort(key=lambda q:(tried.get(q,0)*6+sum(q),q))
    for q in P[:m]: tried[q]=tried.get(q,0)+1
    return P[:m]
if __name__=='__main__':
    tried={}; T=Tri(); T0=time.time(); src=[W] if os.path.exists(W) else []
    for f in ['src/ready/out/skel5.txt']+src:
        for l in open(f):
            c,x=l.rstrip().split(' |')
            if re.sub(r'\d','',c)==code: T.add(x)
    print('cones',len(T.C),'time',time.time()-T0)
    for r in range(int(sys.argv[2])):
        h=T.grid(TOP); h=[q for q in h if q[0]<=q[1]]; h.sort(key=lambda q:(sum(q),q)); print('round',r,'holes to',TOP,':',len(h),'not in full cones',int((~T.f).sum()),h[:6],'%.0f'%(time.time()-T0),flush=True)
        if not h:
            z=T.hole(); print('z3',z)
            if z[1] is None: break
            h=[z[1]]
        if time.time()-T0>float(sys.argv[3]): break
        ask=[f'(0({a})({b})[0({c})])' for a,b,c in full(T,tried)+h[:4]+random.Random(r).sample(h,min(6,len(h)))+[tuple(max(u,q-2*k) for q,u in zip(h[0],U0)) for k in ((h[0][0]-5)//2,(h[0][0]-9)//2,(h[0][0]-13)//2,(h[0][0]-7)//2) if k>0]]
        o=subprocess.run(['src/ready/out/gline4',sys.argv[1],str(int(time.time())%99991)],input='\n'.join(ask),capture_output=True,text=True,env={**os.environ,'DM':'4'}).stdout; open(W,'a').write(o)
        for l in o.splitlines(): T.add(l.split(' |')[1])
