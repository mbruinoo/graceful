# Referee A, own code. (1) folds and unfolds in any mixture: least possible largest step from the star to each line, against its longest loop off v.
# (2) shortest single-jump walk for the 5-node line where the two brackets alone cannot get there.
from itertools import product,combinations
from collections import deque
def tree(p):
    for c in p:
        x=c;k=0
        while x and k<=len(p): x=p[x];k+=1
        if x: return False
    return True
def lines(N):
    out=set()
    for s in product(*[range(N-k+1) for k in range(1,N+1)]):
        A={i:[] for i in range(N+1)}
        for k,l in enumerate(s,1): A[l].append(l+k);A[l+k].append(l)
        par={0:0};st=[0]
        while st:
            x=st.pop()
            for y in A[x]:
                if y not in par: par[y]=x;st.append(y)
        if len(par)==N+1: out.add(tuple(par[c] for c in range(1,N+1)))
    return out
for n in range(3,9):
    N=n-1;L=lines(N);E=[];longest={}
    for t in L:
        p=dict(enumerate(t,1));pi={c:abs(c-p[c]) for c in p};seen=set();cy=[]
        for c in p:
            z=[]
            while c not in seen: seen.add(c);z.append(c);c=pi[c]
            if z and p[z[0]]: cy.append(z)
        longest[t]=max(map(len,cy),default=0)
        for r in range(1,len(cy)+1):
            for Z in combinations(cy,r):
                q=dict(p);k=0
                for z in Z:
                    for c in z: q[c]=0;k+=1
                q=tuple(q[c] for c in range(1,N+1));assert q in L;E.append((k,q,t))
    U={t:t for t in L};star=(0,)*N;best={star:0}
    def f(x):
        while U[x]!=x:x=U[x]
        return x
    E.sort()
    for w in range(1,N+1):
        for k,a,b in E:
            if k==w: U[f(a)]=f(b)
        for t in L:
            if t not in best and f(t)==f(star): best[t]=w
    assert best==longest;print("n",n,"lines",len(L),"least largest step = longest loop off v, for every line")
def jumps(s,t):
    N=len(s);prev={s:None};Q=deque([s])
    while Q:
        c=Q.popleft()
        if c==t:
            w=[]
            while c: w.append(' '.join("%d-%d"%(c[k-1],c[k-1]+k) for k in range(N,0,-1)));c=prev[c]
            return w[::-1]
        for k in range(1,N+1):
            for j in range(N-k+1):
                w=c[:k-1]+(j,)+c[k:]
                if w in prev: continue
                comp=list(range(N+1))
                for i,l in enumerate(w,1):
                    a,b=comp[l],comp[l+i];comp=[b if q==a else q for q in comp]
                if len(set(comp))==1: prev[w]=c;Q.append(w)
for s in [(2,1,0),(2,0,1,0)]:
    print(len(jumps(s,(0,)*len(s)))-1,"jumps:",' | '.join(jumps(s,(0,)*len(s))))
