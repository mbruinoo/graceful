# stepcheck.py N : separate check of the step itself (near.cpp).  Random steps: J new nodes, K arcs re-placed.  For each answer: take some J leaves/nodes' slots out of the new line, close up, and count arcs that agree
# with the old line; at least (old arcs - K) must agree for some choice.  Also: old and new trees are what the names say, both lines graceful and ready at p.
import sys,random,itertools,subprocess; sys.path[:0]=['src/ready','src/skel']; from settle import *
R=random.Random(9); n=int(sys.argv[1])
def arcs(l,keepy):
    c,x=l.split(' |')[:2]; par=[];q=[];P=-1
    for ch in c:
        if ch in '([':
            par.append(q[-1] if q else -1); q.append(len(par)-1)
            if ch=='[': P=len(par)-1
        elif ch in ')]': q.pop()
    t=x.split(); X=[int(a.split(':')[0]) for a in t[:-1]]; E=[(X[par[i]],X[i]) for i in range(1,len(X))]+[(X[i],int(b)) for i,a in enumerate(t[:-1]) for b in a.split(':')[1].split(',') if b]; y=int(t[-1])
    g=lambda E: sorted({q for e in E for q in e})==list(range(len(E)+1)) and sorted(abs(a-b) for a,b in E)==list(range(1,len(E)+1))
    F=E+[(X[P],y)]; D=[(a-(a>y),b-(b>y)) for a,b in E]; assert g(F) and g(D) and X[0]==0; return {tuple(sorted(e)) for e in (F if keepy else D)}
low=stored(3)+stored(4)+R.sample(stored(5),200); T=[]; meta=[]
while len(T)<n:
    l=R.choice(low); u,b=R.choice(ups(re.sub(r'\d','',l.split(' |')[0]))); J=R.randint(1,3); t=task(l,u,J)
    if t: T.append(t)
bad=tot=0; C=Counter()
for K in (0,1,2,3):
    S=T[K::4]; o=run(['src/skel/out/near',str(K),'3','500000'],'\n'.join(S)+'\n',ALLK='1'); i=-1
    for l in o:
        if l[0]!='=': i=int(l.split()[0]); continue
        J,ky,av,tc,_=S[i].split()[:5]; J=int(J); src=S[i].split(' ; ')[1]; A=arcs(src,ky=='1'); N=len(A)
        for _ in range(int(av)): N+=1; A.add((0,N))
        M=arcs(l[2:],False); assert l[2:].split(' |')[0]==tc and len(M)==len(A)+J; best=0
        for D in itertools.combinations(range(1,len(M)+1),J):
            r=lambda q: q-sum(d<q for d in D); best=max(best,len({(r(a),r(b)) for a,b in M if a not in D and b not in D}&A))
        tot+=1; C[K,len(A)-best]+=1; bad+=best<len(A)-K
print('steps checked',tot,'with more arcs re-placed than allowed',bad,'; (allowed, really re-placed): count',dict(sorted(C.items())))
